# Camera lens, 7 elements, 4.86 mm

- lens: US9507127B2/example-6
- source: US9507127B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 1.5
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 4.86 mm.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1263 | 1.2289 | 1.883 / 40.8 | element 1 |
| 2 | 3.9064 | 1.8493 | air |  |
| 3 | -268.58 | 2.6042 | 1.9229 / 20.9 | element 2, asphere |
| 4 | -11.0433 | 0.2496 | air | asphere |
| 5 | 11.821 | 3.7999 | 1.618 / 63.3 | element 3 |
| 6 | -6.2233 | 0.2 | air |  |
| 7 | infinity | 0.6999 | air | stop |
| 8 | -16.955 | 0.8926 | 1.9229 / 18.9 | element 4 |
| 9 | 8.1639 | 0.7 | air |  |
| 10 | -18.5875 | 3 | 1.8061 / 40.9 | element 5, asphere |
| 11 | -6.6535 | 0.1072 | air | asphere |
| 12 | 6.8502 | 3.1999 | 1.618 / 63.3 | element 6 |
| 13 | -6.5074 | 0.8866 | air |  |
| 14 | -4.8272 | 0.8502 | 1.6727 / 32.1 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.2046 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.5611665E-04 | -2.8957254E-04 | 2.1546567E-04 | 2.7371811E-05 | 6.8076988E-07 | -6.0812828E-07 | -1.7060354E-07 |
| 4 | 0 | -1.0796015E-03 | 1.7780246E-03 | -4.491825E-04 | 2.3098774E-06 | 3.6813847E-05 | 7.301641E-06 | -2.1671133E-06 |
| 10 | 0 | 1.9644312E-05 | -1.0102628E-03 | -1.7192549E-04 | -3.2566683E-05 | -1.3779002E-05 | -9.4373256E-06 | -5.6345639E-06 |
| 11 | 0 | 1.8514892E-03 | -2.0314541E-03 | 5.2764382E-04 | 4.969579E-05 | -2.6460249E-05 | -1.0426289E-05 | -1.4972542E-06 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 1.3310841E-07 | 6.9530754E-08 |
| 4 | -1.184949E-06 | 3.4143351E-07 |
| 10 | -1.1508838E-06 | 9.5053859E-07 |
| 11 | 3.908898E-07 | 3.4510843E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
