# Wide-angle lens, 3 elements, 1.0062 mm, f/4.38

- lens: US10634884B2/table-2
- source: US10634884B2
- example: TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0062
- f_number: 4.38
- half_field_deg: 77.51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 2 aspheric surfaces. The focal length is 1.0062 mm
at f/4.38, with a half field of 77.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.26 from surface 1.
- Stop: surface 5.
- F-number 4.38 (focal length divided by entrance pupil diameter).
- Half field: 77.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.524 | 0.48 | 1.53110 / 56.00 | element 1 |
| 2 | 0.763 | 0.87 | air | conic |
| 3 | 1.789 | 1.03 | 1.63600 / 23.90 | element 2, asphere |
| 4 | -5.059 | 0.19 | air |  |
| 5 | infinity | 0.07 | air | stop |
| 6 | infinity | 0.27 | air |  |
| 7 | 4.575 | 0.81 | 1.53110 / 56.00 | element 3 |
| 8 | -1.094 | 1.53 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.6 | 0 | 0 |
| 3 | -1 | -8.72553E-02 | -1.37801E-01 |
| 8 | -1 | 3.74746E-03 | 5.66228E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0062 | mm | 0.00402 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
