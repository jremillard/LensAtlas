# Objective for an argon laser that writes through a quartz window, 9 elements, 27 mm, f/2.5

- lens: US5257136A/embodiment
- source: US5257136A
- example: Table 1 in text.md
- type: laser objective lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27
- f_number: 2.5
- half_field_deg: 4.2
- wavelength_um: 0.5146
- reading: AI

## Description

A laser objective lens by International Business Machines Corporation from the patent "Reverse
telephoto agron objective lens". It has 9 elements with spherical surfaces only. The focal length is
27 mm at f/2.5, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those printed for 0.5146 micron, the wavelength of the argon laser. The table also
  prints them for 0.6050 and 0.5876 micron.

## System

- Object at infinity.
- Stop: 28.25 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.64 | 17.55 | 1.751023 / 50.77 | element 1 |
| 2 | -186.85 | 0.025 | air |  |
| 3 | -186.85 | 3.51 | 1.501225 / 66.95 | element 2 |
| 4 | 17.09 | 10 | air |  |
| 5 | 99.8 | 3.56 | 1.696803 / 54.71 | element 3 |
| 6 | 48.42 | 57.95 | air |  |
| 7 | 998.8 | 5.9 | 1.610735 / 38.03 | element 4 |
| 8 | 112.75 | 0.84 | air |  |
| 9 | 62.74 | 6.3 | 1.656713 / 58.52 | element 5 |
| 10 | -35.14 | 9 | air |  |
| 11 | -25 | 2.16 | 1.657149 / 33.84 | element 6 |
| 12 | 20.93 | 0.025 | air |  |
| 13 | 20.93 | 6.5 | 1.726562 / 50.42 | element 7 |
| 14 | 31.82 | 2.5 | air |  |
| 15 | 58.85 | 6.5 | 1.656713 / 58.52 | element 8 |
| 16 | -54.94 | 0.08 | air |  |
| 17 | 31.61 | 4.94 | 1.656713 / 58.52 | element 9 |
| 18 | -129.8 | 10 | air |  |
| 19 | infinity | 16 | 1.4615 / 67.8 | quartz plate |
| 20 | infinity | 15.96839 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is made for focusing through a quartz plate 16 mm thick. The patent prints neither its
  index (1.4615 for fused quartz at 0.5146 micron is used) nor its distance from the lens (10 is
  taken; it does not change the image quality).
- With the plate the light on the axis comes to one point; the last lens is then 41.97 from the
  focus (printed: about 42.0).
- The table was read by an AI from the text of the patent and traced before it was taken.
