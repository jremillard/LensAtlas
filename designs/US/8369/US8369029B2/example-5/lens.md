# Miniature camera lens, 5 elements, 4.46 mm, f/2.60

- lens: US8369029B2/example-5
- source: US8369029B2
- example: Example 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.46
- f_number: 2.60
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.46 mm at f/2.60, with a
half field of 32.7 degrees. The table gives it focused at infinity and at 1 near distance.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 |
|---|---|---|
| 1 | infinity | 0.117 |
| 2 | 100 | 0.213 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.792566 | 0.578 | 1.603 / 60.6 | element 1, asphere |
| 2 | 26.568405 | 0.06 | air | asphere |
| 3 | infinity | d3 | air | stop |
| 4 | 9.881469 | 0.265 | 1.650 / 21.4 | element 2, asphere |
| 5 | 2.972925 | 0.523 | air | asphere |
| 6 | -6.556053 | 0.283 | 1.650 / 21.4 | element 3, asphere |
| 7 | -9.214037 | 0.277 | air | asphere |
| 8 | -1.653907 | 0.455 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.096819 | 0.246 | air | asphere |
| 10 | 42.735043 | 1.186 | 1.530 / 55.8 | element 5, asphere |
| 11 | 2.414376 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.05821E+01 | 2.35949E-01 | -2.5142E-01 | 3.26068E-01 | -2.57855E-01 | 1.09701E-01 | -5.35551E-03 |
| 2 | -1E+01 | 2.09232E-02 | 5.42368E-02 | -1.05871E-01 | 1.58708E-01 | -6.94658E-02 | 1.04645E-02 |
| 4 | -7.62658E+00 | -4.59845E-02 | 5.27382E-02 | -3.29685E-02 | -9.94128E-02 | 2.19417E-01 | -1.57843E-01 |
| 5 | -1E+00 | -8.44846E-02 | 4.6222E-02 | -6.93804E-02 | -2.10319E-02 | 4.29524E-02 | -3.34595E-02 |
| 6 | 0 | -2.2496E-01 | -1.39479E-01 | 1.30917E-01 | -3.6578E-02 | 5.58152E-02 | 0 |
| 7 | 0 | -1.14818E-01 | -1.35318E-01 | 1.36539E-01 | -3.40275E-02 | 2.67211E-02 | 0 |
| 8 | 0 | 1.9445E-01 | 4.10035E-02 | -2.4429E-01 | 2.96796E-01 | -1.62558E-01 | 3.36143E-02 |
| 9 | -3.11379E+00 | -5.08005E-02 | 1.64555E-01 | -1.19046E-01 | 5.92069E-02 | -2.07759E-02 | 3.27157E-03 |
| 10 | -1E+00 | -9.63755E-03 | -1.9893E-02 | 8.9183E-03 | -8.3736E-04 | -1.29302E-04 | 2.08878E-05 |
| 11 | -1.16549E+01 | -5.25059E-02 | 1.70616E-02 | -6.74919E-03 | 1.45016E-03 | -1.62119E-04 | 7.55832E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.46 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 4.37 | mm | 0.0175 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The first lens element moves for focusing. The table gives the two printed settings, an object at
  infinity and one at 100 mm. An earlier version of this file had the space of the near setting with
  an object at infinity, and 1 taken off the conic constants to bring the rays together. With both
  as printed the rays meet within a few micrometers.
