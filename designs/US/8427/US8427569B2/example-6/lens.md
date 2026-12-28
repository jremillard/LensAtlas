# Miniature camera lens, 5 elements, 5.22 mm, f/2.88

- lens: US8427569B2/example-6
- source: US8427569B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.22
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.22 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.729 | 0.86 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -20.8 | 0.03 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -21.488 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.677 | 0.47 | air | asphere |
| 6 | -7.887 | 0.49 | 1.632 / 23.4 | element 3, asphere |
| 7 | -6.594 | 0.59 | air | asphere |
| 8 | -4.09 | 0.76 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.46 | 0.5 | air | asphere |
| 10 | -2.47 | 0.45 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 3.551 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.437284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.063943 | -3.3617E-03 | -6.0573E-04 | -7.0508E-03 | 2.0424E-03 | 2.2804E-03 | -3.1162E-03 |
| 2 | -30 | -6.0841E-03 | 1.0661E-02 | 1.1803E-03 | -1.3577E-02 | -1.2161E-02 | 1.1602E-02 |
| 4 | -30 | 1.279E-02 | 5.3609E-02 | -3.095E-02 | -1.0729E-02 | 2.3044E-02 | -1.5764E-02 |
| 5 | -0.98249 | 3.1494E-02 | 6.9027E-02 | -3.6243E-02 | 1.6717E-02 | 3.8281E-02 | -2.5688E-02 |
| 6 | 21.294 | -6.3074E-02 | -1.0415E-02 | 2.8631E-02 | -2.0777E-03 | -1.2482E-02 | 1.3343E-02 |
| 7 | 12.399 | -4.4413E-02 | 1.7926E-04 | 2.4801E-03 | 1.6956E-03 | 1.0545E-03 | -3.0496E-04 |
| 8 | 1.1912 | -1.737E-02 | -1.2267E-03 | -1.3597E-03 | -2.7798E-04 | -1.5744E-05 | 5.0323E-05 |
| 9 | -3.5985 | -2.8074E-02 | 1.3549E-02 | -2.6273E-03 | 1.6011E-04 | -1.5354E-05 | 4.0283E-06 |
| 10 | -10.262 | -3.3268E-02 | 9.5151E-03 | -4.237E-04 | -1.5647E-04 | 2.5235E-05 | -1.1601E-06 |
| 11 | -26.98 | -2.7359E-02 | 4.433E-03 | -6.867E-04 | 6.7313E-05 | -4.0187E-06 | 1.3746E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.22 | mm | 0.0209 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.44 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 3.528 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
