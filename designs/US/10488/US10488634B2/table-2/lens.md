# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-2
- source: US10488634B2
- example: TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 80.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 80.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.02 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.53110 / 56.00 | element 1 |
| 2 | 0.710 | 0.63 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 103.173 | 0.94 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.082 | 0.12 | air | asphere |
| 7 | 3.291 | 0.79 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.041 | 1.75 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.855 | 6.40408E-02 | 9.80767E-03 | 3.25727E-02 |
| 5 | 0 | -6.3378E-02 | -4.69E-03 | 6.66947E-01 |
| 6 | 0 | -1.84952E-02 | -8.07561E-03 | -4.11028E-03 |
| 7 | 0 | -1.99942E-02 | 5.82285E-02 | -6.69696E-03 |
| 8 | 0 | 9.92888E-02 | 1.50361E-02 | 2.11181E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00733 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.3 deg | 1.16 | mm | 0.0232 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
