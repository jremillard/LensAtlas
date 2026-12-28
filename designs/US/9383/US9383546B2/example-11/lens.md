# Miniature camera lens, 6 elements, 3.544 mm, f/2.05

- lens: US9383546B2/example-11
- source: US9383546B2
- example: Example 11, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.544
- f_number: 2.05
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.544 mm at f/2.05, with a half field of 41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.107 | air | stop |
| 2 | 1.7451 | 0.486 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -24.89945 | 0.006 | air | asphere |
| 4 | 7.13117 | 0.235 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 2.49019 | 0.453 | air | asphere |
| 6 | 14.04462 | 0.417 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 13.03244 | 0.282 | air | asphere |
| 8 | -6.09899 | 0.511 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.9837 | 0.057 | air | asphere |
| 10 | -1.84491 | 0.278 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -2.01427 | 0.3 | air | asphere |
| 12 | -33.26255 | 0.245 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.16206 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.9322606 | -3.2511301E-01 | 3.2490754E+00 | -1.447856E+01 | 1.5549664E+01 | 6.9303359E+01 | -1.9253683E+02 | -1.2484642E+02 |
| 3 | -1600.7328 | -3.1161172E-01 | 5.1222788E-02 | 1.7935043E+00 | 5.7197315E+00 | -2.4605282E+01 | -5.2290124E+00 | 8.4923363E+01 |
| 4 | -668.80671 | -2.5217866E-01 | 1.285867E+00 | -1.326432E+00 | 2.5078122E+00 | -1.2947664E+01 | 2.3378864E+01 | -1.1655838E+01 |
| 5 | -17.53466 | 6.4351484E-02 | 2.0094691E-01 | -1.3557375E-01 | -1.8675759E-01 | 2.0936534E-01 | -1.5139817E-02 | -1.0740939E-01 |
| 6 | 45.801116 | -3.188456E-01 | 6.7981648E-01 | -7.9151484E-01 | -1.4391961E-01 | 2.8070426E-02 | 1.8898765E+00 | -1.7488253E+00 |
| 7 | 130.34237 | -3.2385486E-01 | 4.6946706E-01 | -1.8503406E-01 | -9.9359831E-01 | 1.7833823E+00 | -8.8278799E-01 | -5.4002484E-01 |
| 8 | -471.91113 | -4.7234334E-01 | 4.8549417E-01 | 1.2149956E-02 | 2.7404204E-01 | -3.0682738E-01 | -6.2239381E-01 | 4.1375737E-01 |
| 9 | -1.000822911 | -2.737063E-01 | 1.4330176E+00 | -8.6586208E-01 | -4.7708207E+00 | 1.1543258E+01 | -8.1023263E+00 | -3.8580862E+00 |
| 10 | -6.0718336 | -2.5932021E-02 | 2.1765459E-01 | 2.6901644E-01 | -8.6212846E-01 | 2.5931366E-01 | 4.550073E-01 | -4.1657905E-01 |
| 11 | -1.1242576 | 2.8755614E-01 | -1.8689342E-01 | -6.6603261E-02 | 7.1225916E-02 | 5.0277021E-03 | -4.1262044E-02 | 1.0136775E-02 |
| 12 | -17.683144 | -7.8222012E-02 | -6.2201784E-02 | 5.7094544E-02 | 1.0230097E-02 | -5.1097103E-03 | -3.1084171E-03 | -9.2768013E-04 |
| 13 | -4.543719 | -2.8470193E-01 | 3.0139997E-01 | -1.3536008E-01 | 1.3474422E-02 | 1.4958665E-02 | -9.282336E-03 | 2.7695136E-03 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 1.2011695E+03 | -2.0390551E+03 | 1.4056018E+03 | -8.3794053E+01 | -3.8668914E+02 | 1.4661387E+02 |
| 3 | -4.5978484E+01 | -8.9419245E+01 | 9.2069832E+00 | 2.2165961E+02 | -2.2762648E+02 | 6.9693006E+01 |
| 4 | -1.0278231E+01 | 6.4082729E+00 | 2.0677732E+01 | -3.5046021E+01 | 2.3697099E+01 | -6.4018603E+00 |
| 5 | 1.9256901E-01 | -3.7457577E-02 | -3.7145863E-01 | 5.4303049E-01 | -3.1707065E-01 | 7.0340358E-02 |
| 6 | -6.8569417E-01 | 1.0373302E+00 | 1.3752003E-01 | -2.4184503E-01 | -1.0078462E-01 | 7.0712383E-02 |
| 7 | -3.2780657E-01 | 1.2580808E+00 | 6.9788094E-01 | -2.2948971E+00 | 1.3867277E+00 | -2.6531113E-01 |
| 8 | 5.0966241E-01 | -3.0299151E-01 | -3.0037654E-01 | 3.1425851E-01 | -1.0810372E-01 | 1.4949897E-02 |
| 9 | 8.2221966E+00 | -2.4284949E+00 | -1.5748178E+00 | 6.8053648E-01 | 2.5542704E-01 | -1.212981E-01 |
| 10 | 2.088971E-01 | -1.30172E-01 | 5.2710253E-02 | 7.5257259E-03 | -1.216507E-02 | 2.4170963E-03 |
| 11 | 2.5248702E-02 | -1.1175198E-02 | -5.0681997E-03 | 3.7473673E-03 | -6.085542E-04 | 8.2290576E-06 |
| 12 | 1.3022933E-03 | 2.1956139E-04 | -5.3596657E-04 | 2.3882198E-04 | -4.8820933E-05 | 3.9913331E-06 |
| 13 | -7.6811589E-05 | -2.9649105E-04 | 5.7335014E-05 | 2.9715601E-05 | -1.3189372E-05 | 1.4886566E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.544 | mm | 0.0142 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.114 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
