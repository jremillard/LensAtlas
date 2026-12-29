# Camera lens, 5 elements, 5.55 mm

- lens: US8670192B2/example-15
- source: US8670192B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 1.8
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 5.55 mm.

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
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.8765 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.4409 | 1.3315 | air |  |
| 3 | 5.3988 | 3.4859 | 1.788 / 47.4 | element 2 |
| 4 | -7.5103 | 0.1965 | air |  |
| 5 | infinity | 1.5267 | air | stop |
| 6 | -4.3503 | 0.7 | 1.63355 / 23.6 | element 3, asphere |
| 7 | 7.2713 | 0.15 | air | asphere |
| 8 | 4.9101 | 2.4224 | 1.51104 / 56.8 | element 4, asphere |
| 9 | -5.528 | 0.2 | air | asphere |
| 10 | 6.1001 | 1.4002 | 1.51104 / 56.8 | element 5, asphere |
| 11 | 75.3572 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.8241 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.7440981E-06 | -9.6345305E-04 | -6.4239487E-04 | -5.2163716E-05 | 1.0528584E-04 | 7.5800068E-05 | -3.2348986E-05 |
| 7 | -1 | -1.2911222E-03 | -9.5196425E-04 | 4.1149386E-04 | 4.2120433E-04 | 7.372552E-05 | -2.5307069E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.4902256E-03 | 3.5535859E-03 | 1.3340416E-04 | 4.1279565E-05 | 2.141653E-05 | 1.0289107E-05 | -1.8921903E-05 |
| 9 | -6.247 | -4.9032362E-03 | -1.8539365E-03 | -1.6877995E-04 | 2.4208521E-04 | -7.9950162E-06 | 3.6742002E-05 | 0 |
| 10 | -1 | -2.1962282E-03 | 5.3251865E-04 | 9.2118751E-05 | -2.7613823E-05 | -2.0470402E-05 | -5.5298423E-07 | 0 |
| 11 | -1 | 4.2458089E-03 | 5.9757467E-04 | 1.7503558E-04 | -3.8332672E-05 | -6.0283584E-05 | 6.9269169E-06 | 0 |

| surface | A10 |
|---|---|
| 6 | -2.5366681E-05 |
| 7 | -1.4400348E-05 |
| 8 | 3.0905318E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
