# Reproduction lens, 7 elements, 100 mm, f/1.8

- lens: US4517589A/table-10
- source: US4517589A
- example: TABLE 10 in text.md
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

- Object at a distance of 787.51 from surface 1.
- Stop: 19.52 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.32 | 22.17 | 1.6935 / 53.2 | element 1 |
| 2 | 555.26 | 0.13 | air |  |
| 3 | 46.067 | 21.33 | 1.6935 / 53.2 | element 2 |
| 4 | 643.3 | 4.17 | 1.62364 / 36.5 | element 3 |
| 5 | 26.048 | 32.45 | air |  |
| 6 | -28.681 | 5.83 | 1.69895 / 30.1 | element 4 |
| 7 | 127.04 | 15.92 | 1.6935 / 53.2 | element 5 |
| 8 | -47.433 | 0.2 | air |  |
| 9 | -449.49 | 9.17 | 1.6935 / 53.2 | element 6 |
| 10 | -65.928 | 0.17 | air |  |
| 11 | 144.747 | 9.17 | 1.6935 / 50.3 | element 7 |
| 12 | -285.68 | 26.35 | air |  |
| 13 | infinity | 38.67 | 1.51633 / 64.1 |  |
| 14 | infinity | 7.82732 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Abbe number of element 7 is printed as 50.3. All the other tables have 53.2 with this index,
  so it is probably a misprint.
- The object distance is not printed. It follows from the printed magnification.
- The last glass is the beam splitter.
- The table was read by an AI from the text of the patent and traced before it was taken.
