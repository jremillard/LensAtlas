# Zoom lens, 10 elements, 29 to 67.8 mm, f/3.6 to 4.6

- lens: US4810072A/example-8
- source: US4810072A
- example: Numerical Example 8 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.8
- f_number: 3.6 to 4.6
- half_field_deg: 36.7 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 29 to 67.8 mm at f/3.6 to 4.6, with a half field of 36.7 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 32.495 | 0.308 | 2.3 | 37.7475 |
| 2 | 50 | not given | not given | 9.2 | 7.583 | 12.205 | 37.69172 |
| 3 | 67.8 | 4.6 | 17.7 | 0.754 | 13.75 | 20.6 | 37.62174 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.22 | 1.9 | 1.72 / 50.2 | element 1 |
| 2 | infinity | 7.75 | air | asphere |
| 3 | -281.22 | 1.5 | 1.834 / 37.2 | element 2 |
| 4 | 71.55 | 2 | air |  |
| 5 | 35.45 | 3.9 | 1.76182 / 26.6 | element 3 |
| 6 | 214.68 | d6 | air |  |
| 7 | 39.01 | 3.1 | 1.60311 / 60.7 | element 4 |
| 8 | -903.41 | 1.8 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 24.76 | 4.5 | 1.48749 / 70.2 | element 5 |
| 11 | 96.37 | 0.28 | air |  |
| 12 | 19.74 | 4.2 | 1.48749 / 70.2 | element 6 |
| 13 | 44.96 | 1.15 | air |  |
| 14 | -580.44 | 3 | 1.84666 / 23.9 | element 7 |
| 15 | 17.07 | 2.05 | air |  |
| 16 | 135.51 | 2.6 | 1.78472 / 25.7 | element 8 |
| 17 | -39.57 | d17 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -43.44 | 1.3 | 1.834 / 37.2 | element 9 |
| 20 | -51.8 | 2.3 | 1.48749 / 70.2 | element 10 |
| 21 | -36.81 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 2 | 0 | 2.71E-02 | 1.69E-05 | 1.48E-08 | 5.17E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Numerical Example 8 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Numerical Example 8 in text.md |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | Numerical Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 18 is an opening that cuts off stray light (flare cut); it moves on its own.
- The image distance is not printed.
- Surface 2 is printed as "Asphere" without a radius; its curvature is in the term A of power 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
