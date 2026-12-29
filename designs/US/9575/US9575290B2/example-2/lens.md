# Miniature camera lens, 5 elements, 4.14 mm

- lens: US9575290B2/example-2
- source: US9575290B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 2.49
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.14 mm.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.20953 | 0.557 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 6.34736 | 0.035 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | -12.41916 | 0.334 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.59086 | 0.243 | air | asphere |
| 6 | 1.51945 | 0.253 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 1.53247 | 0.506 | air | asphere |
| 8 | 22.97492 | 0.347 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 11.07829 | 0.258 | air | asphere |
| 10 | 1.59864 | 0.455 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.31294 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5034002 | 2.7523193E-03 | 8.3810939E-02 | -3.1555637E-01 | 5.2597344E-01 | -6.172308E-01 | 3.1068326E-01 | -1.8390534E-01 |
| 2 | 0 | -1.091617E-01 | 9.7155408E-02 | -1.687749E-01 | -5.4165804E-03 | -8.8550197E-01 | 1.915813E+00 | -1.0901241E+00 |
| 4 | 8.9999996 | 3.8018349E-02 | 1.8719409E-01 | -3.709449E-02 | -4.1299418E-01 | -8.265589E-01 | 3.1122672E+00 | -2.0018729E+00 |
| 5 | 2.1182039 | 7.4686573E-02 | 9.4484787E-01 | -3.8655127E+00 | 1.4807325E+01 | -3.5451241E+01 | 4.6271911E+01 | -2.3829567E+01 |
| 6 | -0.3 | -2.5245366E-01 | 4.0275021E-01 | -8.4792305E-01 | 1.7966091E+00 | -2.8519073E+00 | 2.5499657E+00 | -9.2434443E-01 |
| 7 | 0 | -1.9177048E-01 | 1.0816451E-01 | 5.6363101E-02 | -2.2196894E-01 | 1.4907902E-01 | -2.2808436E-03 | -1.8580023E-02 |
| 8 | -0.63 | -7.2840681E-02 | -6.4988376E-02 | 3.1706121E-01 | -6.0114459E-01 | 4.5768624E-01 | -1.2424004E-01 | 2.9764653E-03 |
| 9 | -0.72000474 | -3.146509E-01 | 3.7165461E-01 | -2.5672764E-01 | 6.9520019E-02 | -2.3578346E-03 | 3.8205068E-03 | -2.0117135E-03 |
| 10 | -3.9053284 | -6.2831023E-01 | 4.619246E-01 | -1.5678321E-01 | 2.3561103E-02 | 1.8528115E-04 | -4.7352427E-04 | 3.9996048E-05 |
| 11 | -5.9895168 | -3.2033794E-01 | 2.3376089E-01 | -1.2413305E-01 | 4.5585865E-02 | -1.0279032E-02 | 1.241316E-03 | -5.969252E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.116 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
