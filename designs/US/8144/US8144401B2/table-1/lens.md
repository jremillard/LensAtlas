# Projection lens, 13 elements, 20.62 mm, f/2.4

- lens: US8144401B2/table-1
- source: US8144401B2
- example: Table 1 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.62
- f_number: 2.4
- half_field_deg: 34.51
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Young Optics Inc. from the patent "Zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 20.62 mm at f/2.4, with a half field of 34.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 20. The lens table prints only the whole space. The Zemax file has the
  stop 0.24 behind surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.51 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.18 | 5.22 | 1.73 / 54.7 | element 1 |
| 2 | infinity | 0.15 | air |  |
| 3 | 52.76 | 2.66 | 1.49 / 70.2 | element 2 |
| 4 | 25.73 | 10.53 | air |  |
| 5 | -444.49 | 1.93 | 1.85 / 23.8 | element 3 |
| 6 | 33.82 | 18.59 | air |  |
| 7 | -154.43 | 2.42 | 1.49 / 70.2 | element 4 |
| 8 | 40.62 | 4.81 | air |  |
| 9 | 56.04 | 7.51 | 1.81 / 25.4 | element 5 |
| 10 | -86.23 | 21.81 | air |  |
| 11 | 45.04 | 4.32 | 1.71 / 53.9 | element 6 |
| 12 | -291.19 | 0.16 | air |  |
| 13 | 19.68 | 4.15 | 1.77 / 49.6 | element 7 |
| 14 | 24.23 | 3.41 | air |  |
| 15 | 164.61 | 1.61 | 1.72 / 29.5 | element 8 |
| 16 | 23.25 | 2.47 | air |  |
| 17 | 37.68 | 1.67 | 1.85 / 23.8 | element 9 |
| 18 | 14.88 | 5.7 | 1.5 / 81.5 | element 10 |
| 19 | -19.28 | 2.68 | 1.72 / 29.5 | element 11 |
| 20 | -45.35 | 0.48 | air |  |
| 21 | 29.47 | 3.33 | 1.77 / 49.6 | element 12 |
| 22 | 29.91 | 2.36 | air |  |
| 23 | infinity | 2.3 | 1.85 / 23.8 | element 13 |
| 24 | -44.77 | 28.4063 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.62 | mm | 0.0825 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table in the text of the patent (see text.md). A program compared the numbers with
  the Zemax file `US08144401-1.zmx` from the page
  [projectors](https://www.lens-designs.com/projectors) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The Zemax file differs from the patent: index of surface 18: 1.5 here, 1.5 there.
