# Zoom lens, 8 elements, 3.2 to 7.99 mm, f/1.85 to 3.1

- lens: US8824058B2/example-4
- source: US8824058B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.2 to 7.99
- f_number: 1.85 to 3.1
- half_field_deg: 46.62 to 21.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 3.2 to 7.99 mm at f/1.85 to 3.1, with a half
field of 46.62 to 21.57 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.2 | 1.85 | 46.625 | 12.04 | 7.09 | 0 |
| 2 | 7.99 | 3.1 | 21.575 | 3.55 | 0.95 | 6.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7205 | 0.8 | 1.7859 / 44.2 | element 1 |
| 2 | 8.786 | 3.01 | air |  |
| 3 | -36.6744 | 2.61 | 1.53389 / 56 | element 2, asphere |
| 4 | -19.6099 | 0.39 | air | asphere |
| 5 | 421.7536 | 0.7 | 1.7859 / 44.2 | element 3 |
| 6 | 5.9262 | 2.47 | air |  |
| 7 | 8.0207 | 1.54 | 1.92286 / 18.9 | element 4 |
| 8 | 11.4973 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.3062 | 1.5 | 1.53389 / 56 | element 5, asphere |
| 11 | 55.2334 | 0.1 | air | asphere |
| 12 | 9.4789 | 4.16 | 1.497 / 81.5 | element 6 |
| 13 | -11.265 | 0.92 | air |  |
| 14 | 14.8237 | 0.7 | 1.92286 / 20.9 | element 7 |
| 15 | 6.0417 | 0.94 | air |  |
| 16 | 16.2485 | 2.19 | 1.51742 / 52.4 | element 8 |
| 17 | -15.4996 | d17 | air |  |
| 18 | infinity | 1.01 | 1.51633 / 64.1 |  |
| 19 | infinity | 6.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.3060144E-04 | 1.43624994E-03 | -3.55884451E-05 | -3.08553414E-05 | 2.83817696E-06 | 1.7958638E-07 | -3.24112553E-08 |
| 4 | 0 | -2.45942098E-03 | 2.89828666E-03 | -3.71151955E-04 | -2.14177604E-05 | 3.61955608E-06 | 5.91009605E-07 | 1.81447671E-08 |
| 10 | 0 | 1.76814202E-03 | -1.21678337E-03 | 6.06179046E-04 | -8.58569578E-05 | -4.99796243E-06 | 6.97601547E-07 | 1.81003252E-07 |
| 11 | 0 | 1.62203935E-03 | -2.45116314E-04 | 3.88478822E-04 | -2.21235612E-05 | -9.42747893E-06 | 1.19048864E-06 | -6.305766E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.20108913E-09 | 5.15204525E-10 | -6.86137874E-11 | 0 | 0 | 0 | 0 |
| 4 | -1.28743984E-08 | -1.5124454E-09 | 2.22680423E-10 | 0 | 0 | 0 | 0 |
| 10 | 4.91247208E-09 | -4.43304548E-10 | -2.94072014E-10 | 3.45122935E-11 | -1.4337407E-11 | -3.18348899E-12 | 3.91257516E-13 |
| 11 | 6.49947884E-09 | 3.66517494E-09 | 5.85100526E-11 | -1.74157715E-10 | 2.94645898E-11 | -4.90574065E-13 | -6.76391292E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 7.99 | mm | 0.032 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
