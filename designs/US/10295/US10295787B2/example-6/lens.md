# Wide-angle lens, 4 elements, 0.7 mm, f/5.22

- lens: US10295787B2/example-6
- source: US10295787B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.7
- f_number: 5.22
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus". It has 4 elements
and 4 aspheric surfaces. The focal length is 0.7 mm at f/5.22, with a half field of 110 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -15, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.817 | 0.9 | 1.883 / 40.76 | element 1 |
| 2 | 2.522 | 3.07 | air |  |
| 3 | -3.438 | 6 | 1.80625 / 40.91 | element 2, asphere |
| 4 | -3.697 | 1.93 | air | asphere |
| 5 | infinity | 0.78 | air | stop |
| 6 | 2.067 | 1.79 | 1.497 / 81.54 | element 3, asphere |
| 7 | -0.86 | 0.5 | 1.80625 / 40.91 | element 4 |
| 8 | -1.438 | 0.2 | air | asphere |
| 9 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.60187E-02 | -5.07766E-03 | 3.76355E-04 |
| 4 | -8.856 | -1.6191E-02 | 2.66712E-03 | -1.96497E-04 |
| 6 | 0 | 8.72028E-02 | -1.45021E-03 | 5.65187E-02 |
| 8 | -0.613 | 1.20896E-01 | -5.03443E-02 | 1.92782E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 1.89 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, curved image surface.
