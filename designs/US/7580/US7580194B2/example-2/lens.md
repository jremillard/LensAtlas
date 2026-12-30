# Zoom projection lens, 9 elements, 19.85 to 23.78 mm, f/2.6 to 2.62

- lens: US7580194B2/example-2
- source: US7580194B2
- example: Example 2 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 19.85 to 23.78
- f_number: 2.6 to 2.62
- half_field_deg: 29.54 to 25.01
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Hon Hai for a projector. The rows run from the screen side to the display.
It has 9 elements with spherical surfaces only. The focal length is 19.85 to 23.78 mm at f/2.6 to
2.62, with a half field of 29.54 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d8 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 19.85 | 5000 | 2.6 | 29.54 | 11.5163 | 22.65 | 0.07445002 |
| 2 | 23.78 | 5000 | 2.62 | 25.01 | 3.8665 | 25.6352 | 0.06015353 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.616 | 3.729 | 1.7443 / 44.1361 | element 1 |
| 2 | 193.967 | 0.15 | air |  |
| 3 | 50.663 | 1.5 | 1.5341 / 53.4969 | element 2 |
| 4 | 15.025 | 8.959 | air |  |
| 5 | -95.706 | 1.5 | 1.5255 / 65.9149 | element 3 |
| 6 | 25.238 | 5.165 | air |  |
| 7 | 24.634 | 3.171 | 1.6204 / 60.3236 | element 4 |
| 8 | 46.23 | d8 | air |  |
| 9 | 60.737 | 3.378 | 1.6204 / 60.3236 | element 5 |
| 10 | -70.331 | 0.15 | air |  |
| 11 | 20.058 | 3.373 | 1.6204 / 60.3236 | element 6 |
| 12 | 68.583 | 7.618 | air |  |
| 13 | infinity | 1.043 | air | stop |
| 14 | -23.911 | 2.13 | 1.7552 / 27.5795 | element 7 |
| 15 | 26.524 | 0.731 | air |  |
| 16 | -241.965 | 4.271 | 1.6814 / 50.8697 | element 8 |
| 17 | -20.977 | 0.15 | air |  |
| 18 | 32.984 | 2.915 | 1.6332 / 57.8925 | element 9 |
| 19 | -49.181 | d19 | air |  |
| 20 | infinity | 1.05 | 1.5069 / 63.12827 | glass block or cover glass |
| 21 | infinity | 1.85 | air |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.85 | mm | 0.0794 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 23.78 | mm | 0.0951 | printed | Example 2 in text.md |
| f_1_8 | focal length of surfaces 1 to 8 alone | position 1 | -34.9895 | mm | 0.14 | printed | Example 2 in text.md |
| f_9_19 | focal length of surfaces 9 to 19 alone | position 1 | 26.2553 | mm | 0.105 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns of index and Abbe number are mixed up in the patent: numbers such as 44.8504 stand
  under Nd. All orders were tried. Only the one used here gives the printed focal lengths of the
  whole lens at both ends and of both groups to 0.4 %, keeps the image in place, and is sharp over
  the field.
- Which Abbe number belongs to which index was decided by the pairs of the table and is less
  certain.
- The distance of the screen is not printed. Used is 5 m: there the image lies at the same place for
  both ends of the zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
