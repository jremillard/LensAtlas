# Wide-angle lens, 3 elements, 1.006 mm, f/3.37

- lens: US10634884B2/table-9
- source: US10634884B2
- example: TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.006
- f_number: 3.37
- half_field_deg: 78.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 2 aspheric surfaces. The focal length is 1.006 mm
at f/3.37, with a half field of 78.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.58 from surface 1.
- Stop: surface 5.
- F-number 3.37 (focal length divided by entrance pupil diameter).
- Half field: 78.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.797 | 0.49 | 1.53110 / 56.00 | element 1 |
| 2 | 1.181 | 1.21 | air | conic |
| 3 | 1.926 | 1.16 | 1.65100 / 21.50 | element 2, asphere |
| 4 | -330.631 | 0.07 | air |  |
| 5 | infinity | 0.07 | air | stop |
| 6 | infinity | 0.08 | air |  |
| 7 | 4.688 | 0.76 | 1.53110 / 56.00 | element 3 |
| 8 | -0.948 | 1.39 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.5 | 0 | 0 |
| 3 | 0 | -4.20293E-02 | -7.59411E-02 |
| 8 | 0 | 1.45942E-03 | -2.48153E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.006 | mm | 0.00402 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 78.7 deg | 1.26 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 0.98 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
