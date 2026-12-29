# Miniature camera lens, 5 elements, 3.95 mm

- lens: US9547156B2/example-4
- source: US9547156B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.4
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.95 mm.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.4712 | 0.73 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 8.6666 | 0.05 | air | asphere |
| 4 | -37.825 | 0.28 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 6.1461 | 0.47 | air | asphere |
| 6 | -27.3017 | 0.28 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 12.7314 | 0.26 | air | asphere |
| 8 | -3.2505 | 0.71 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.8673 | 0.29 | air | asphere |
| 10 | -6.5194 | 0.33 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.3376 | 0.56 | air | asphere |
| 12 | infinity | 0.31 | 1.567 / 37.8 |  |
| 13 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.17162398 | -6.1724718E-02 | 6.9677005E-01 | -4.9034883E+00 | 3.3760884E+01 | -1.9351203E+02 | 8.2142836E+02 | -2.5139166E+03 |
| 3 | -1135.6121 | -1.1623566E-01 | 6.3647213E-01 | -1.1403773E+00 | -1.1947879E+00 | 7.9122665E+00 | -9.075836E+00 | -4.134039E+00 |
| 4 | -945.05748 | -6.7405731E-02 | 7.3619349E-02 | -2.1572169E-01 | 8.6664344E+00 | -7.7254171E+01 | 3.6874329E+02 | -1.1488228E+03 |
| 5 | -1.10081746 | 5.4479962E-02 | -4.3878153E-01 | 2.0500557E+00 | -4.17166E+00 | 1.7835839E+00 | 8.2872587E+00 | -1.3691501E+01 |
| 6 | -3859050.4 | -9.5629492E-02 | 6.105781E-01 | -3.549458E+00 | 6.6634997E+00 | -2.6990232E+00 | -1.1830961E+01 | 1.9242533E+01 |
| 7 | 18.358218 | 2.0280728E-02 | -5.2495739E-01 | 3.5550042E+00 | -2.3091405E+01 | 1.0249486E+02 | -3.282954E+02 | 7.7189648E+02 |
| 8 | -0.53785541 | -6.2958302E-02 | 1.3579304E-01 | 5.6097808E-01 | -6.240759E+00 | 2.7327322E+01 | -7.7706761E+01 | 1.5926013E+02 |
| 9 | -1.20761913 | 6.4329945E-03 | 2.8202693E-01 | -7.1533932E-01 | 3.9360211E+00 | -1.5806695E+01 | 4.0202325E+01 | -7.1160857E+01 |
| 10 | -3.1512776 | -1.0234558E-01 | 4.0371457E-01 | -1.139965E+00 | 2.9815697E+00 | -6.7855635E+00 | 1.1977574E+01 | -1.5694399E+01 |
| 11 | -1.0051591406 | 1.7690686E-02 | -8.6318452E-01 | 1.5067108E+00 | -1.950897E+00 | 2.8088304E+00 | -4.1550986E+00 | 4.9292969E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6019804E+03 | -9.1746664E+03 | 1.0988746E+04 | -9.3794852E+03 | 5.3948348E+03 | -1.8677923E+03 | 2.9293088E+02 |
| 3 | 1.1149555E+01 | -1.590892E+00 | 1.0442194E+01 | -4.0364655E+01 | 4.3972311E+01 | -1.932582E+01 | 2.7559075E+00 |
| 4 | 2.5367293E+03 | -4.1061314E+03 | 4.8733651E+03 | -4.1258231E+03 | 2.3500591E+03 | -8.0305791E+02 | 1.2371822E+02 |
| 5 | 4.4168845E+00 | 1.9082266E-02 | 1.1383114E+01 | -1.2289725E+01 | -3.7172731E+00 | 1.0236891E+01 | -3.8280201E+00 |
| 6 | -4.6266218E+00 | -7.5492489E+00 | -6.9919776E+00 | 2.2451802E+01 | -1.5603266E+01 | 3.5799674E+00 | 4.9052689E-02 |
| 7 | -1.3383425E+03 | 1.7046276E+03 | -1.5721436E+03 | 1.0193759E+03 | -4.3976704E+02 | 1.1314507E+02 | -1.3119397E+01 |
| 8 | -2.4088753E+02 | 2.6873217E+02 | -2.1866709E+02 | 1.2681462E+02 | -4.9961061E+01 | 1.2028843E+01 | -1.3350871E+00 |
| 9 | 9.2219256E+01 | -8.8379837E+01 | 6.1746705E+01 | -3.0420642E+01 | 9.9672345E+00 | -1.9426538E+00 | 1.6999876E-01 |
| 10 | 1.4992106E+01 | -1.0320218E+01 | 5.0434955E+00 | -1.7026103E+00 | 3.7684296E-01 | -4.91466E-02 | 2.8608764E-03 |
| 11 | -4.2717176E+00 | 2.6559613E+00 | -1.1739888E+00 | 3.6091123E-01 | -7.3490494E-02 | 8.91717E-03 | -4.8732466E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.27 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
