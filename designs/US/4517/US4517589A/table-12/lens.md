# Reproduction lens, 7 elements, 100 mm, f/1.8

- lens: US4517589A/table-12
- source: US4517589A
- example: TABLE 12 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 12.6
- magnification: -0.12
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon for a machine that reads coloured papers. It makes a picture reduced to 0.12 on line
sensors. A thick beam splitter plate between lens and sensors divides the light into two colour
ranges.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 815.36 from surface 1.
- Stop: 19.26 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.245 | 11.66 | 1.6935 / 53.2 | element 1 |
| 2 | 363.69 | 0.13 | air |  |
| 3 | 47.293 | 17.35 | 1.6935 / 53.2 | element 2 |
| 4 | 471.86 | 7.17 | 1.62588 / 35.7 | element 3 |
| 5 | 26.845 | 31.7 | air |  |
| 6 | -29.04 | 9.47 | 1.69895 / 30.1 | element 4 |
| 7 | 395.26 | 11.79 | 1.6935 / 53.2 | element 5 |
| 8 | -50.5 | 0.2 | air |  |
| 9 | -323.18 | 6.74 | 1.6935 / 53.2 | element 6 |
| 10 | -64.04 | 0.17 | air |  |
| 11 | 194.09 | 5.71 | 1.6935 / 53.2 | element 7 |
| 12 | -198.2 | 26.35 | air |  |
| 13 | infinity | 38.67 | 1.51633 / 64.1 |  |
| 14 | infinity | 11.851 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It follows from the printed magnification.
- The last glass is the beam splitter.
- The table was read by an AI from the text of the patent and traced before it was taken.
