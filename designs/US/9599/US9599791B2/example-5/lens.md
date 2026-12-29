# Miniature camera lens, 5 elements, 3.865 mm

- lens: US9599791B2/example-5
- source: US9599791B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.865
- f_number: 2.85
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.865 mm.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.37486 | 0.618 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 10.04697 | 0.216 | air | asphere |
| 3 | infinity | 0.042 | air | stop |
| 4 | -4.33499 | 0.265 | 1.63351 / 23.63 | element 2, asphere |
| 5 | -23.99267 | 0.457 | air | asphere |
| 6 | -11.39922 | 0.326 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -9.87457 | 0.326 | air | asphere |
| 8 | -2.0045 | 0.459 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.09745 | 0.23 | air | asphere |
| 10 | 240.483 | 0.458 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.46297 | 0.516 | air | asphere |
| 12 | infinity | 0.221 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 1 | -4.75808 | 2.4676693E-01 | -5.7779345E-01 | 2.3965663E+00 | -4.8746537E+00 | 4.556933E+00 | -1.6294026E+00 |
| 2 | -1.00000289051 | 3.352243E-03 | 2.1492051E-01 | -1.3842029E+00 | 2.8328474E+00 | -2.5112471E+00 | 7.7661571E-01 |
| 4 | -20.105551 | 8.8609243E-02 | -3.6976981E-01 | 1.9053994E+00 | -4.578809E+00 | 5.17806E+00 | -2.2072044E+00 |
| 5 | -51.693599 | 8.5405587E-02 | 3.0184724E-02 | 9.5271678E-01 | -3.1317261E+00 | 4.0336277E+00 | -1.8671613E+00 |
| 6 | -5.0978009 | 9.4562452E-02 | -1.1544343E+00 | 1.8970906E+00 | -1.0402069E+00 | -3.7947331E-01 | 3.6044139E-01 |
| 7 | 27.218927 | -9.5476845E-02 | -6.2743253E-01 | 1.0615214E+00 | -7.7911072E-01 | 2.1386936E-01 | -3.8267252E-03 |
| 8 | 2.3499984 | -5.2584168E-02 | -8.6231398E-01 | 2.0382911E+00 | -2.3519525E+00 | 1.6316045E+00 | -5.0060551E-01 |
| 9 | -2.5458004 | -6.3239908E-02 | -9.4335096E-02 | 2.9653984E-01 | -3.5923521E-01 | 2.779196E-01 | -9.9183052E-02 |
| 10 | -9.2000184 | -2.662344E-02 | 1.072061E-01 | -2.331055E-01 | 1.6845862E-01 | -4.8786357E-02 | 4.9299152E-03 |
| 11 | -6.1344724 | -1.2758255E-01 | 2.1718113E-01 | -2.4903715E-01 | 1.535512E-01 | -4.8309632E-02 | 6.1315027E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.865 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.914 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
