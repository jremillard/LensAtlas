# Water immersion microscope objective with correction ring, 40x, NA 1.2, second form

- lens: US11520131B2/table-4
- source: US11520131B2
- example: Table 4, FIG. 5, in text.md
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.12
- numerical_aperture: 1.2
- wavelength_um: 0.54607
- reading: AI

## Description

A microscope objective by Carl Zeiss Microscopy GmbH from the patent "Objective for a microscope".
It works through water and a cover glass. Seven lenses in the middle move together to correct for
the thickness of the cover glass; the table has the settings for a thin, a normal and a thick one.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), and the Abbe number is the one of the e line.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 0.3125.
- Image plane: the specimen at the rear face of the cover glass, at the printed distance, the last
  thickness.

| position | cover glass | d6 | d16 | d21 | d22 |
|---|---|---|---|---|---|
| 1 | 0.14 | 0.106 | 0.316 | 0.303 | 0.14 |
| 2 | 0.17 | 0.183 | 0.239 | 0.281 | 0.17 |
| 3 | 0.19 | 0.241 | 0.181 | 0.266 | 0.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.312 | 2.07 | 1.72539 / 34.47 | patent surface 22 |
| 2 | 9.039 | 1 | 1.59446 / 68.02 | patent surface 21 |
| 3 | 4.371 | 4.4036 | air | patent surface 20 |
| 4 | -4.94 | 0.9 | 1.64132 / 42.20 | patent surface 19 |
| 5 | 22.548 | 5.869 | 1.43985 / 94.49 | patent surface 18 |
| 6 | -6.895 | d6 | air | patent surface 17 |
| 7 | 10.592 | 4.554 | 1.43985 / 94.49 | patent surface 16 |
| 8 | -51.212 | 0.159 | air | patent surface 15 |
| 9 | 865.32 | 0.95 | 1.73234 / 54.45 | patent surface 14 |
| 10 | 7.717 | 7.65 | 1.43985 / 94.49 | patent surface 13 |
| 11 | -7.885 | 0.95 | 1.75844 / 52.08 | patent surface 12 |
| 12 | -16.908 | 0.06 | air | patent surface 11 |
| 13 | 16.078 | 4.15 | 1.48794 / 84.07 | patent surface 10 |
| 14 | -17.277 | 0.95 | 1.64132 / 42.20 | patent surface 9 |
| 15 | 9.858 | 6 | 1.51976 / 52.14 | patent surface 8 |
| 16 | -14.227 | d16 | air | patent surface 7 |
| 17 | 6.876 | 3.154 | 1.59446 / 68.02 | patent surface 6 |
| 18 | 18.04 | 0.06 | air | patent surface 5 |
| 19 | 3.76 | 3.735 | 1.88815 / 40.52 | patent surface 4 |
| 20 | 0.918 | 0.82 | 1.46008 / 67.68 | patent surface 3 |
| 21 | infinity | d21 | 1.33419 / 55.88 | patent surface 2 |
| 22 | infinity | d22 | 1.52559 / 54.3 | cover glass, patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2, normal cover glass | 4.12 | mm | 0.02 | printed | text |
| bf_1 | paraxial focus from the last surface | position 1 | 0.14 | mm | 0.006 | printed | Table 6, thickness of the cover glass |
| bf_2 | paraxial focus from the last surface | position 2 | 0.17 | mm | 0.006 | printed | Table 6, thickness of the cover glass |
| bf_3 | paraxial focus from the last surface | position 3 | 0.19 | mm | 0.006 | printed | Table 6, thickness of the cover glass |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the middle position is for the usual cover glass of 0.17 mm. The specimen lies directly
  behind the glass.
- The tube lens of the patent (focal length 164.5 mm) stands 114.4 behind the objective by Table 5
  (126.5 by the text); it is the one of US7268953B2 embodiment 1.
- Misprints corrected: the index of lens L6 is printed 1.58794 with an Abbe number of 84.07 and
  taken as 1.48794, the glass that Zeiss uses in US7268953B2 with that Abbe number; radius 8 of the
  patent is printed 14.277 and taken as 14.227. The light then meets within 0.06 waves at NA 1.2 for
  the normal cover glass (43 waves with the printed numbers), and the printed magnifications and
  places of the inner images (4.325, -21.974; -7.257, 42.001) follow.
- **Doubtful values:** the printed `f_2` is 4.12, the value of the first form; this table gives
  4.175.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the field of 0.3125 is a height at the specimen, which is the image plane
  of this table; LensAtlas had it as a height at the object, which is infinitely far away. The lens
  is listed from the camera side to the specimen: the object lies at infinity, and the image plane
  is the specimen.
