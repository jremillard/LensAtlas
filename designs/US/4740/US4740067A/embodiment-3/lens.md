# Projection lens, 6 elements, 31.9 mm, f/4

- lens: US4740067A/embodiment-3
- source: US4740067A
- example: Embodiment 3 (Table 3) in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.9
- f_number: 4
- half_field_deg: 12.8
- magnification: -0.042
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Projection lens system". It
throws microfilm onto the screen of a reader; the image is turned by a prism in front of the lens,
so the stop lies at the front. It has 6 elements with spherical surfaces only and a glass plate. The
focal length is 31.9 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 783.102 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.451 | 3.5 | 1.67003 / 47.15 | element 1, stop |
| 2 | -9.631 | 1.2 | 1.70154 / 41.15 | element 2 |
| 3 | 22.727 | 2.3 | air |  |
| 4 | 21.351 | 1 | 1.7856 / 42.81 | element 3 |
| 5 | 10.981 | 9.3 | air |  |
| 6 | 31.561 | 3.9 | 1.60311 / 60.74 | element 4 |
| 7 | -25.188 | 0.5 | air |  |
| 8 | 12.748 | 4.5 | 1.6779 / 53.38 | element 5 |
| 9 | -87.749 | 1.5 | 1.6815 / 36.64 | element 6 |
| 10 | 9.057 | 16.69 | air |  |
| 11 | infinity | 3 | 1.5168 / 64.12 |  |
| 12 | infinity | 0.06331377 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.9 | mm | 0.128 | printed | Embodiment 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the magnification, -0.042.
  The object is the screen, the image is the microfilm.
- The printed total length and the printed ratios of focal lengths follow from the table: SUM T =
  47.390 f1/f = 1.55 f4/f = -4.02 r4/r5 = 1.94 f34/f = 0.68.
- The table was read by an AI from the text of the patent and traced before it was taken.
