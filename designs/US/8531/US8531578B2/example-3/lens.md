# Wide-angle lens, 4 elements, 0.753 mm, f/2.8

- lens: US8531578B2/example-3
- source: US8531578B2
- example: Example 3, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.753
- f_number: 2.8
- half_field_deg: 100.11
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide angle optical system, imaging
lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric surfaces. The
focal length is 0.753 mm at f/2.8, with a half field of 100.11 degrees.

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
- Half field: 100.105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.984 | 1.2 | 1.83481 / 42.72 | element 1 |
| 2 | 3.657 | 2.473 | air |  |
| 3 | 2.957 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 0.692 | 0.863 | air | asphere |
| 5 | 2.001 | 1.65 | 1.80542 / 26.13 | element 3, asphere |
| 6 | -11.213 | 0.646 | air | asphere |
| 7 | infinity | 0.385 | air | stop |
| 8 | 5.618 | 1.513 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -0.907 | 0.9 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -30 | -1.7603E-02 | 2.2353E-03 | -1.4527E-04 | 4.0508E-06 | 0 |
| 4 | -1 | -4.767E-02 | -6.3674E-02 | 3.2022E-02 | -4.5557E-03 | 0 |
| 5 | 0 | 3.0319E-02 | -4.64E-02 | 1.9102E-02 | -2.8174E-03 | 0 |
| 6 | 0 | 1.0089E-03 | 1.9847E-02 | -8.0153E-03 | -4.528E-04 | 8.411E-04 |
| 8 | 0 | -1.8624E-01 | 2.8312E-01 | -3.0529E-01 | 1.2919E-01 | 0 |
| 9 | -2 | -1.5315E-01 | 1.3069E-01 | -9.6264E-02 | 2.8352E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.753 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.351 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1.699 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
