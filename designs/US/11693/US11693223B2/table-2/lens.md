# Microscope objective with a liquid lens for focusing, 45x/0.50

- lens: US11693223B2/table-2
- source: US11693223B2
- example: Specifications of exemplary embodiment (2), Table 2, with configuration 1 of Table 3, in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- numerical_aperture: 0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A plan apochromatic microscope objective by Qioptiq that focuses without moving, from the patent
"Autofocusing microscope objective". A liquid lens (Arctic 39N0) sits at the stop: a voltage bends
the surface between two liquids and shifts the focus by up to 25 µm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 3.6.
- Field: image heights up to 0.23.
- Image plane: the specimen, at the back of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18.98786 | air | plane of the mounting shoulder |
| 2 | 8.6135 | 2.8 | 1.54739 / 53.63 |  |
| 3 | -4.8225 | 2.2 | 1.55232 / 63.46 |  |
| 4 | 3.125 | 0.75 | air |  |
| 5 | infinity | 0.1 | air |  |
| 6 | infinity | 0.9 | 1.52309 / 55.42 | liquid lens |
| 7 | infinity | 0.96 | 1.38417 / 60.45 | liquid lens |
| 8 | infinity | 0.33 | 1.38417 / 60.45 | liquid lens |
| 9 | infinity | 0.71 | 1.50635 / 39.95 | aperture stop, the surface between the two liquids |
| 10 | infinity | 0.2 | 1.50635 / 39.95 | liquid lens |
| 11 | infinity | 0.55 | 1.52309 / 55.42 | liquid lens |
| 12 | infinity | 0.75 | air |  |
| 13 | -10.995 | 1.2 | 1.63775 / 42.41 |  |
| 14 | 10.447 | 1.8 | 1.52855 / 76.98 |  |
| 15 | -7.641 | 0.16 | air |  |
| 16 | 5.6636 | 2.5 | 1.63775 / 42.41 |  |
| 17 | 3.2393 | 3.5 | 1.43875 / 94.95 |  |
| 18 | -33.764 | 0.445 | air |  |
| 19 | 3.9251 | 2.28 | 1.52855 / 76.98 |  |
| 20 | -17.675 | 0.16 | air |  |
| 21 | 3.045 | 2.1 | 1.52855 / 76.98 |  |
| 22 | -2.7205 | 0.9 | 1.88300 / 40.76 |  |
| 23 | 3.1645 | 0.54705 | air |  |
| 24 | infinity | 0.17 | 1.51112 / 60.41 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | Table 1 |
| bf | paraxial focus from the front of the cover glass, in glass |  | 0.17 | mm | 0.004 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surfaces are listed from the side of the camera to the specimen, as in the patent: light from
  far away is brought together in the specimen.
- **Doubtful values:** `bf` is printed 0.17, calculated 0.1713 for rays near the axis; the best
  focus at full aperture is at 0.171.
- Other states of the liquid lens (radius of surface 9; thickness of surfaces 8 and 9; focus behind
  the cover glass, in air): 115, 0.32, 0.72, -0.0125; -120, 0.33, 0.71, +0.0125; 57, 0.28, 0.76,
  -0.025; -59, 0.34, 0.70, +0.025. All four were traced: the best focus follows within 0.001 mm and
  the light on the axis meets within 0.11 waves.
- Surface 1 of the patent, a plane in air 5 mm in front of the shoulder, is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
