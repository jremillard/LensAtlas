# Miniature camera lens, 6 elements, 8.52 mm, f/2.2

- lens: US11828919B2/example-3
- source: US11828919B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.52
- f_number: 2.2
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 8.52 mm at f/2.2, with a half field of 16.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 16.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8995 | air | stop |
| 2 | 2.2871 | 1.3693 | 1.544 / 55.93 | element 1, asphere |
| 3 | -15.3383 | 0.0584 | air | asphere |
| 4 | 18.8279 | 0.3 | 1.671 / 19.24 | element 2, asphere |
| 5 | 6.4894 | 0.4083 | air | asphere |
| 6 | 9.9497 | 0.3141 | 1.535 / 55.69 | element 3, asphere |
| 7 | 3.4425 | 0.5035 | air | asphere |
| 8 | 4.2718 | 0.2874 | 1.671 / 19.24 | element 4, asphere |
| 9 | 2.9246 | 1.8028 | air | asphere |
| 10 | -3.4563 | 0.4251 | 1.535 / 55.69 | element 5, asphere |
| 11 | infinity | 0.1281 | air | asphere |
| 12 | infinity | 0.922 | 1.671 / 19.24 | element 6, asphere |
| 13 | -5.5101 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.4689 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.355105E-03 | -1.768674E-03 | 1.059017E-03 | -2.168198E-04 | -6.798243E-06 | -6.113038E-06 | 4.467841E-06 | 5.361593E-07 | -2.952544E-07 |
| 3 | 0 | -9.797409E-02 | 3.334359E-01 | -4.899161E-01 | 4.423636E-01 | -2.579866E-01 | 9.788493E-02 | -2.340938E-02 | 3.205623E-03 | -1.914175E-04 |
| 4 | 0 | -1.739604E-01 | 5.632463E-01 | -8.667104E-01 | 8.29155E-01 | -5.118246E-01 | 2.060339E-01 | -5.243798E-02 | 7.633144E-03 | -4.794493E-04 |
| 5 | 0 | -6.758144E-02 | 3.101591E-01 | -4.198441E-01 | 2.427545E-01 | 7.809869E-02 | -2.105068E-01 | 1.407805E-01 | -4.500452E-02 | 5.837077E-03 |
| 6 | 0 | 2.767478E-02 | 1.255964E-01 | -2.255538E-01 | 8.570056E-02 | 2.742256E-01 | -4.05482E-01 | 2.382776E-01 | -6.294112E-02 | 5.099242E-03 |
| 7 | 0 | -3.219821E-02 | 1.237755E-01 | -1.893732E-01 | -2.412849E-01 | 1.557741E+00 | -2.615251E+00 | 2.212134E+00 | -9.592176E-01 | 1.666827E-01 |
| 8 | 0 | -3.611356E-02 | -6.457191E-02 | 5.961301E-01 | -1.966157E+00 | 4.315867E+00 | -5.971677E+00 | 5.004747E+00 | -2.326397E+00 | 4.592638E-01 |
| 9 | 0 | -6.546105E-02 | 7.792336E-01 | -4.332785E+00 | 1.543132E+01 | -3.409997E+01 | 4.74742E+01 | -4.048819E+01 | 1.931294E+01 | -3.9402E+00 |
| 10 | 0 | 1.312439E-02 | -3.368385E-02 | 1.629967E-02 | 1.166136E-02 | -1.650791E-02 | 8.366689E-03 | -2.193626E-03 | 2.945171E-04 | -1.603394E-05 |
| 11 | -1 | 7.957217E-02 | -1.457823E-01 | 1.115573E-01 | -5.587786E-02 | 2.066506E-02 | -5.763605E-03 | 1.105736E-03 | -1.236683E-04 | 5.910896E-06 |
| 12 | -1 | 4.665122E-02 | -7.985356E-02 | 5.261129E-02 | -2.403601E-02 | 9.382848E-03 | -3.017761E-03 | 6.519138E-04 | -7.814628E-05 | 3.874142E-06 |
| 13 | 0 | -8.236069E-03 | -1.005658E-02 | 1.111595E-02 | -8.429528E-03 | 4.224157E-03 | -1.305856E-03 | 2.37438E-04 | -2.329908E-05 | 9.559453E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.52 | mm | 0.0341 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.4 deg | 2.56 | mm | 0.0423 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 2.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
