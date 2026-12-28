# Wide-angle lens, 6 elements, 2.42 mm, f/2.3

- lens: US9857567B2/example-2
- source: US9857567B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.42
- f_number: 2.3
- half_field_deg: 56.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 8 aspheric surfaces. The focal length is 2.42 mm at f/2.3, with a half field of
56.1 degrees.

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
- Half field: 56.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2863 | 1.6384 | 1.755 / 52.32 | element 1 |
| 2 | 4.399 | 1.6406 | air |  |
| 3 | -331.8913 | 1.5 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 2.746 | 1.8021 | air | asphere |
| 5 | -1651.5669 | 2.585 | 1.6336 / 23.61 | element 3, asphere |
| 6 | -8.4101 | 1.6657 | air | asphere |
| 7 | infinity | 0.1009 | air | stop |
| 8 | 34.6154 | 2.5421 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -8.341 | 0.159 | air | asphere |
| 10 | 4.1669 | 1.9868 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -2.8021 | 0.1 | air | asphere |
| 12 | -4.372 | 1.6164 | 1.95906 / 17.47 | element 6 |
| 13 | -17.2422 | 3.8098 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -44016.836 | 1.656317E-18 | 1.6759009E-02 | -9.5142714E-04 | -2.4611974E-03 | -1.3572837E-04 | 4.7624384E-04 | 2.0367712E-05 |
| 4 | 0.0791805 | 1.0651118E-18 | 2.6450853E-02 | 2.1218993E-04 | -4.4730736E-03 | -3.2259348E-03 | 2.6472498E-03 | 8.9156055E-04 |
| 5 | -28023936001 | 9.2042922E-19 | -3.5714504E-04 | 2.2856927E-03 | -1.1604011E-03 | -7.4233129E-04 | 5.0568242E-04 | 1.4329202E-04 |
| 6 | 1.020563 | -2.7032971E-19 | 5.8869937E-03 | -1.4767692E-05 | -5.5676126E-03 | 2.2132624E-03 | 3.2874915E-03 | -1.605061E-03 |
| 8 | -185.32747 | 4.9239968E-17 | 2.9409076E-03 | 2.9949945E-03 | -2.1765012E-03 | -5.7369858E-04 | 4.6733861E-04 | -1.3254321E-05 |
| 9 | 7.3796861 | -4.1578423E-18 | -2.2820046E-05 | -3.6419773E-03 | 1.7406001E-03 | 6.9078916E-04 | -4.4514242E-04 | -1.0474607E-04 |
| 10 | 0.1992384 | 1.5563044E-18 | -3.1141677E-03 | -3.6390079E-03 | 2.0821282E-03 | 1.4561386E-03 | -9.5090266E-04 | -3.639398E-04 |
| 11 | -0.2527112 | -2.6679346E-19 | 6.0398333E-03 | 9.8285858E-03 | -2.6872199E-03 | -4.2133807E-03 | 1.6565516E-03 | 1.9637149E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -6.4511035E-05 | -1.8168646E-06 | 5.9611708E-06 | 1.0981882E-07 | -3.6386762E-07 | -3.9673562E-09 | 1.3863436E-08 |
| 4 | -8.845184E-04 | -1.5014762E-04 | 1.702759E-04 | 1.6044654E-05 | -1.9418936E-05 | -1.037708E-06 | 1.288944E-06 |
| 5 | -1.0680638E-04 | -1.6794796E-05 | 1.3544781E-05 | 1.2136167E-06 | -1.0684994E-06 | -5.2944979E-08 | 5.1030611E-08 |
| 6 | -1.0674795E-03 | 5.6583172E-04 | 1.8153934E-04 | -1.1542707E-04 | -8.7717326E-06 | 1.3690073E-05 | -2.0883691E-06 |
| 8 | -5.8557475E-05 | 2.1177374E-06 | 4.6736205E-06 | -7.0170902E-08 | -2.3734464E-07 | 1.837889E-10 | 7.310961E-09 |
| 9 | 5.4381309E-05 | 8.4129646E-06 | -3.6836599E-06 | -3.9740999E-07 | 1.4923178E-07 | 1.1059341E-08 | -3.6204847E-09 |
| 10 | 2.5879305E-04 | 5.5537823E-05 | -4.1763882E-05 | -5.3188425E-06 | 4.0199082E-06 | 3.1069208E-07 | -2.270052E-07 |
| 11 | -9.0939186E-04 | -5.4318223E-04 | 2.8726806E-04 | 9.2268116E-05 | -5.3219691E-05 | -9.5196956E-06 | 5.7679663E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 7.8458218E-11 | -2.97299E-10 | -6.5325283E-13 | 2.7275617E-12 |
| 4 | 3.7169318E-08 | -4.6066858E-08 | -5.6531992E-10 | 6.8655317E-10 |
| 5 | 1.2806224E-09 | -1.3447222E-09 | -1.3206877E-11 | 1.495596E-11 |
| 6 | -8.7303629E-07 | 3.5102782E-07 | 2.3079285E-08 | -1.6127385E-08 |
| 8 | 3.6280326E-11 | -1.2398661E-10 | -5.5703321E-13 | 8.8528471E-13 |
| 9 | -1.6724023E-10 | 4.8595427E-11 | 1.0593147E-12 | -2.7809168E-13 |
| 10 | -1.0061467E-08 | 6.9520046E-09 | 1.3795439E-10 | -8.9256444E-11 |
| 11 | 5.4483335E-07 | -3.3666151E-07 | -1.3267904E-08 | 8.1410215E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.42 | mm | 0.00968 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
