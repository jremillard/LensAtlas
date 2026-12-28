# Wide-angle lens, 4 elements, 1.97 mm, f/2.42

- lens: US12710621B2/embodiment-3
- source: US12710621B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.97
- f_number: 2.42
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photography optical lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.97 mm at f/2.42, with a half field of 45.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.121 | air | stop |
| 2 | 0.7341 | 0.294 | 1.497 / 81.6 | element 1, asphere |
| 3 | 1.861 | 0.077 | air | asphere |
| 4 | infinity | 0.092 | air |  |
| 5 | -8.3048 | 0.14 | 1.669 / 19.5 | element 2, asphere |
| 6 | -27.5668 | 0.12 | air | asphere |
| 7 | -1.3049 | 0.247 | 1.544 / 56 | element 3, asphere |
| 8 | -0.7548 | 0.175 | air | asphere |
| 9 | infinity | 0.368 | air |  |
| 10 | 1.7234 | 0.25 | 1.544 / 56 | element 4, asphere |
| 11 | 0.6389 | 0.501 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.8942811E-01 | 2.605671E+01 | -6.33588993E+02 | 8.7117648E+03 | -6.92456484E+04 | 3.10969971E+05 | -7.14140664E+05 |
| 3 | 0 | -2.97273876E-01 | 1.32693241E+01 | -4.8172161E+02 | 9.0853076E+03 | -1.04016455E+05 | 7.01564227E+05 | -2.57006264E+06 |
| 5 | 0 | -1.59661096E+00 | 3.06330646E+01 | -1.68684055E+03 | 4.77527339E+04 | -8.40116325E+05 | 9.43241896E+06 | -6.74395085E+07 |
| 6 | 0 | -4.74725559E-01 | -2.15298263E+01 | 7.86761515E+02 | -1.92472871E+04 | 3.00933684E+05 | -3.09313558E+06 | 2.11654434E+07 |
| 7 | 0 | 2.85246828E-02 | -1.65757445E+00 | 2.63295616E+01 | 5.57971869E+01 | -4.67663225E+03 | 5.96872787E+04 | -3.7515066E+05 |
| 8 | -1 | -7.78611401E-01 | 2.37322082E+01 | -4.7573701E+02 | 6.18406759E+03 | -5.2207971E+04 | 2.99007215E+05 | -1.17927482E+06 |
| 10 | -1 | -2.35295736E+00 | 4.8956582E+00 | -6.06979111E+00 | 3.78064381E-01 | 1.57112885E+01 | -3.32109992E+01 | 3.79610888E+01 |
| 11 | -1 | -2.83129426E+00 | 8.27998382E+00 | -2.035404E+01 | 3.82613968E+01 | -5.35493849E+01 | 5.52644368E+01 | -4.18240429E+01 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | 6.17527783E+05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 3.92949394E+06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 2.96077286E+08 | -7.2399193E+08 | 7.50660917E+08 | 0 | 0 | 0 |
| 6 | -9.51909993E+07 | 2.69448025E+08 | -4.33639909E+08 | 3.01403714E+08 | 0 | 0 |
| 7 | 1.32192415E+06 | -2.66366411E+06 | 2.87506621E+06 | -1.29197382E+06 | 0 | 0 |
| 8 | 3.22016737E+06 | -6.06662214E+06 | 7.73826325E+06 | -6.38342201E+06 | 3.07442972E+06 | -6.56749587E+05 |
| 10 | -2.81253717E+01 | 1.41591562E+01 | -4.84241272E+00 | 1.08208842E+00 | -1.42918943E-01 | 8.47356154E-03 |
| 11 | 2.30164707E+01 | -9.06208387E+00 | 2.47740016E+00 | -4.45166399E-01 | 4.71354492E-02 | -2.22196867E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.82 | mm | 0.143 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
