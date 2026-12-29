# Camera lens, 6 elements, 0.93 mm

- lens: US9019634B2/example-8
- source: US9019634B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.93
- f_number: 2
- half_field_deg: 100.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 0.93 mm.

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
- Half field: 100.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9353 | 1.0001 | 1.7725 / 49.6 | element 1 |
| 2 | 3.3026 | 2.33152 | air |  |
| 3 | -9.2276 | 1.00002 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.8067 | 1.19161 | air | asphere |
| 5 | -14.7807 | 1.70001 | 1.6336 / 23.6 | element 3, asphere |
| 6 | -4.2006 | 0.61714 | air | asphere |
| 7 | infinity | 0.20001 | air | stop |
| 8 | 3.2299 | 1.5002 | 1.755 / 52.3 | element 4 |
| 9 | -3.0919 | 0.40417 | air |  |
| 10 | -2.3268 | 0.60198 | 1.9229 / 18.9 | element 5 |
| 11 | 8.1157 | 0.10004 | air |  |
| 12 | 2.9136 | 1.50009 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -1.6243 | 0.5 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.09866 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.165001E-02 | 9.5757739E-03 | 1.0451234E-03 | -2.8985068E-03 | -9.2399451E-06 | 1.4244246E-04 |
| 4 | -1 | 7.9228128E-03 | 1.9838866E-02 | 1.7711872E-02 | 8.628876E-03 | -2.2026234E-03 | -5.8572144E-03 |
| 5 | -1 | 7.5105232E-03 | -9.3254512E-03 | -1.9101014E-05 | 3.4820491E-03 | 1.6050183E-03 | -2.3049936E-03 |
| 6 | -1 | -2.6184159E-03 | 3.2705289E-03 | -4.4794584E-04 | 7.0603398E-05 | 4.1220718E-04 | 4.7444046E-04 |
| 12 | -1 | -2.6813985E-02 | -5.7551683E-03 | 5.9193536E-03 | 3.1091072E-03 | 5.1868097E-04 | 1.4364395E-04 |
| 13 | -1 | -1.5195553E-03 | 3.0531743E-02 | 1.3435523E-03 | -3.2356532E-03 | 1.6948655E-04 | 3.5038515E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.93 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.9 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
