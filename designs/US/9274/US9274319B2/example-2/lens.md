# Miniature camera lens, 5 elements, 3.66 mm, f/2.02

- lens: US9274319B2/example-2
- source: US9274319B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.02
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.66 mm at f/2.02, with a half field of 39.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.221 | air | stop |
| 2 | 1.48711 | 0.576 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -48.69923 | 0.09 | air | asphere |
| 4 | -2.59267 | 0.258 | 1.6335 / 23.62 | element 2, asphere |
| 5 | -11.74413 | 0.144 | air | asphere |
| 6 | 2.69604 | 0.256 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 2.63066 | 0.483 | air | asphere |
| 8 | -3.37527 | 0.71 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.07355 | 0.414 | air | asphere |
| 10 | 65.7819 | 0.261 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.23284 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.562 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.4088685 | 6.8322612E-02 | -5.3240416E-01 | 4.6053536E+00 | -1.535135E+01 | 2.2267411E+01 | -9.8051395E+00 | 5.9443522E+00 |
| 3 | -8.7480709 | -3.4870417E-01 | 3.05717E+00 | -1.5166393E+01 | 4.5362648E+01 | -7.4108755E+01 | -1.5795975E+00 | 2.886121E+02 |
| 4 | -29.757546 | -8.1078728E-02 | 1.5975657E+00 | -7.6273157E+00 | 2.289187E+01 | -4.7993237E+01 | 6.2211437E+01 | -6.6383894E+00 |
| 5 | -2.9425292 | -7.8675452E-02 | 3.4850945E+00 | -2.0997923E+01 | 7.5979423E+01 | -1.7161782E+02 | 2.1243348E+02 | -6.4125109E+01 |
| 6 | -4.9293239 | -5.0613466E-01 | 2.3139225E+00 | -8.3239934E+00 | 2.4503298E+01 | -8.8831607E+01 | 2.4721086E+02 | -3.2514548E+02 |
| 7 | -1.19602572 | -3.2821284E-02 | -4.8828018E-01 | 7.9968368E-01 | -2.1841829E-02 | -9.0057662E-01 | -1.6879037E+00 | 4.117868E+00 |
| 8 | -1.38745971 | -8.8598471E-02 | 1.1310818E+00 | -2.0860026E+00 | -1.7284114E+01 | 9.6099662E+01 | -2.0106409E+02 | 1.8351386E+02 |
| 9 | -0.67493397 | 6.4224152E-01 | -4.4916262E+00 | 2.1136598E+01 | -5.6744098E+01 | 8.4703239E+01 | -5.6909364E+01 | -1.5406461E+01 |
| 10 | 0.5510672 | -2.6976787E-01 | 1.2241351E-01 | -1.3578743E-01 | 6.2516346E-01 | -8.7472325E-01 | 5.425031E-01 | -1.6031006E-01 |
| 11 | -1.17430779 | -7.4487498E-01 | 8.2529406E-01 | -3.8404107E-01 | 6.570047E-02 | 8.5778834E-02 | -2.0286287E-01 | 1.7823424E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -5.6621313E+01 | 1.1230858E+02 | -8.6384485E+01 | 1.7341765E+01 | 1.0198367E+01 | -4.0841693E+00 |
| 3 | -6.0063409E+02 | 4.8953907E+02 | 5.2288012E+01 | -4.1149106E+02 | 2.9629176E+02 | -7.1936083E+01 |
| 4 | -1.3020378E+02 | 1.8272082E+02 | -6.91354E+00 | -1.9502241E+02 | 1.7481367E+02 | -4.9613923E+01 |
| 5 | -2.6839518E+01 | -6.385447E+02 | 1.9894397E+03 | -2.554223E+03 | 1.5965718E+03 | -4.0174613E+02 |
| 6 | -3.1054662E+01 | 5.1332574E+02 | -2.0141515E+02 | -6.3904776E+02 | 7.6292601E+02 | -2.5665569E+02 |
| 7 | 5.2849658E+00 | -1.8834899E+01 | 1.4384166E+01 | 1.7302255E+00 | -6.7262874E+00 | 2.2783547E+00 |
| 8 | -1.9439067E+01 | -6.1938964E+01 | -3.9601069E+01 | 1.2230152E+02 | -7.8517137E+01 | 1.6944873E+01 |
| 9 | 5.1768567E+01 | -2.1176786E+01 | -1.8042773E+01 | 2.2251784E+01 | -8.9474275E+00 | 1.3226049E+00 |
| 10 | 1.3232722E-02 | 6.0436664E-03 | 1.4854825E-02 | -2.2818661E-02 | 1.0572152E-02 | -1.6382448E-03 |
| 11 | -5.0739758E-02 | -2.0445611E-02 | 1.8662435E-02 | -4.8058229E-03 | 3.5744103E-04 | 2.0389794E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.109 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
