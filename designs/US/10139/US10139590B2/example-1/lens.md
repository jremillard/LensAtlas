# Miniature camera lens, 6 elements, 6.357 mm, f/1.6

- lens: US10139590B2/example-1
- source: US10139590B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.357
- f_number: 1.6
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 6.357 mm at f/1.6, with a
half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.96626 | 1.041 | 1.58913 / 61.13 | element 1 |
| 2 | 6.04412 | 1.452 | air |  |
| 3 | 39.31445 | 2.303 | 1.53114 / 55.43 | element 2, asphere |
| 4 | -14.82695 | 1.249 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 8.12612 | 3.986 | 1.755 / 52.32 | element 3 |
| 7 | -9.59351 | 0.213 | air |  |
| 8 | 13.45347 | 0.862 | 1.6335 / 23.62 | element 4, asphere |
| 9 | 4.49407 | 0.272 | air | asphere |
| 10 | 6.95694 | 3.535 | 1.53114 / 55.43 | element 5, asphere |
| 11 | -6.90337 | 0.653 | air | asphere |
| 12 | -7.61947 | 1 | 1.6335 / 23.62 | element 6, asphere |
| 13 | 64 | 0.5 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.018 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.3121862 | 0 | -4.4258557E-04 | -1.9845611E-03 | 2.3590298E-03 | -8.4077086E-04 | -2.8379594E-04 | 2.6375152E-04 |
| 4 | -4.4886953 | 3.4019471E-18 | -2.09341E-03 | 1.5756263E-03 | -1.398901E-03 | 4.5961367E-04 | 1.2210694E-04 | -1.102672E-04 |
| 8 | -5.7906717 | 7.5148512E-18 | -1.2840622E-02 | -2.7330482E-03 | 1.9061964E-03 | 2.3899366E-04 | -1.2563519E-04 | -1.0156591E-05 |
| 9 | -0.11046299 | -1.5361009E-17 | -1.4034463E-02 | -3.8747158E-03 | 1.05811E-03 | 1.1441788E-03 | -5.0726998E-05 | -1.7529566E-04 |
| 10 | 0.234374 | 5.6977853E-18 | 4.6667347E-03 | -6.3317864E-04 | -2.7486415E-03 | 1.3925749E-03 | 2.9390443E-04 | -2.6302044E-04 |
| 11 | -5.9849832 | -1.0561143E-17 | 1.1764196E-02 | 9.4776724E-04 | -2.7589356E-03 | 7.9001135E-04 | 2.5670125E-04 | -1.4739602E-04 |
| 12 | -4.3793212 | -8.0610909E-18 | 1.1546156E-02 | 7.7476464E-03 | -8.8844533E-03 | 7.3722187E-04 | 1.4796068E-03 | -4.1910423E-04 |
| 13 | 2.8790801 | 2.0888022E-16 | 9.1058223E-03 | -2.8814135E-03 | 1.5175227E-03 | -8.3714749E-04 | -3.0163393E-04 | 3.2079338E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.7484872E-05 | -2.5466482E-05 | 4.4810552E-06 | 1.0584876E-06 | -2.5467682E-07 | -1.6115682E-08 | 4.7985712E-09 |
| 4 | 1.0181918E-05 | 8.3910793E-06 | -1.7670355E-06 | -2.5951248E-07 | 8.1113E-08 | 2.7348614E-09 | -1.2360429E-09 |
| 8 | 2.736063E-06 | 6.3152907E-07 | -2.2119539E-08 | -2.1257166E-08 | 1.3588309E-10 | 2.864894E-10 | -7.2221727E-12 |
| 9 | 1.7461924E-05 | 8.8682424E-06 | -6.8825784E-07 | -2.9054335E-07 | 1.3351831E-08 | 3.5769552E-09 | 3.1245372E-11 |
| 10 | 5.8761963E-06 | 1.795607E-05 | -1.5150828E-06 | -6.0863415E-07 | 7.2012132E-08 | 7.5194384E-09 | -1.036575E-09 |
| 11 | -1.3817352E-05 | 1.0413297E-05 | 1.2273567E-06 | -3.6660398E-07 | -5.8212564E-08 | 4.7732006E-09 | 9.7897662E-10 |
| 12 | -9.8387083E-05 | 4.7164227E-05 | 1.445388E-06 | -2.1509924E-06 | 1.1307183E-07 | 3.5562844E-08 | -3.6558908E-09 |
| 13 | -4.5769308E-05 | -1.5926607E-05 | 3.4187946E-06 | 5.6421745E-07 | -1.3667759E-07 | -6.5987652E-09 | 1.8087969E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.357 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.111 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
