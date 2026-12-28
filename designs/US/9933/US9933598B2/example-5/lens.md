# Wide-angle lens, 6 elements, 2.87 mm, f/2.3

- lens: US9933598B2/example-5
- source: US9933598B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.3
- half_field_deg: 58.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 6 aspheric surfaces. The focal length is 2.87 mm at f/2.3, with a half field of
58.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.2584 | 1 | 1.804 / 46.58 | element 1 |
| 2 | 3.8429 | 1.6335 | air |  |
| 3 | -10.0651 | 2.2 | 1.53112 / 55.3 | element 2, asphere |
| 4 | -55.1329 | 0.8532 | air | asphere |
| 5 | -166666.6667 | 2.4357 | 1.804 / 46.58 | element 3 |
| 6 | -5.8233 | 1.7783 | air |  |
| 7 | infinity | 1.8288 | air | stop |
| 8 | -9.4408 | 0.9789 | 1.63367 / 23.82 | element 4, asphere |
| 9 | -10.4372 | 0.13 | air | asphere |
| 10 | 3.5426 | 2.4 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -2.8572 | 0.13 | air | asphere |
| 12 | -5.1 | 1.2327 | 1.92286 / 18.9 | element 6 |
| 13 | 26.322 | 3.5023 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.7347279E-18 | 9.0547914E-03 | 2.3712507E-04 | -2.4194279E-04 | -6.795036E-05 | 6.8335375E-06 | 7.7545917E-06 |
| 4 | 0 | 0 | 8.7727822E-03 | 2.7184851E-03 | -1.4752149E-03 | 3.1084942E-04 | 1.4291042E-05 | -1.9178495E-05 |
| 8 | 0 | 1.2133643E-17 | 1.6689016E-02 | -8.3507744E-03 | 1.0649061E-02 | -7.5817871E-03 | 1.6441056E-03 | 6.4836626E-04 |
| 9 | 0 | 8.8338318E-18 | -7.4345497E-03 | 2.2118965E-02 | -1.0000354E-02 | -1.4720831E-03 | 2.6487029E-03 | -3.0285049E-04 |
| 10 | 0 | -1.1875349E-17 | -1.8729974E-02 | 1.1709718E-02 | 2.2596119E-03 | -5.7716912E-03 | 1.6597222E-03 | 4.8183095E-04 |
| 11 | 0 | -5.3033494E-17 | 3.1831774E-02 | -6.1531221E-02 | 7.0890522E-02 | -3.3821948E-02 | 1.4126421E-03 | 4.1692269E-03 |

| surface | A10 |
|---|---|
| 3 | -1.2260121E-06 |
| 4 | 5.2616458E-08 |
| 8 | -3.3088937E-04 |
| 9 | -1.9471899E-04 |
| 10 | -2.1900226E-04 |
| 11 | -9.9495484E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
