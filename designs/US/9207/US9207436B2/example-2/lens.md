# Miniature camera lens, 5 elements, 3.817 mm, f/2.4

- lens: US9207436B2/example-2
- source: US9207436B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.817
- f_number: 2.4
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.817
mm at f/2.4, with a half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.204 | air | stop |
| 2 | 1.46815 | 0.663 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 7.8 | 0.047 | air | asphere |
| 4 | 35.55561 | 0.281 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 4.69346 | 0.471 | air | asphere |
| 6 | -31.90267 | 0.281 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 13.81823 | 0.257 | air | asphere |
| 8 | -3.31161 | 0.702 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.86653 | 0.292 | air | asphere |
| 10 | -8.08175 | 0.333 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.31136 | 0.557 | air | asphere |
| 12 | infinity | 0.308 | 1.567 / 37.8 |  |
| 13 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.17085831 | -6.2889498E-02 | 6.9912586E-01 | -4.9053998E+00 | 3.3756239E+01 | -1.9351399E+02 | 8.2142901E+02 | -2.5139137E+03 |
| 3 | -1258.2978 | -1.1806216E-01 | 6.3723176E-01 | -1.1387155E+00 | -1.1939865E+00 | 7.9105453E+00 | -9.0812002E+00 | -4.1422795E+00 |
| 4 | -12.824317 | -6.7525323E-02 | 7.2585715E-02 | -2.1715395E-01 | 8.6652836E+00 | -7.7253596E+01 | 3.6874601E+02 | -1.1488184E+03 |
| 5 | -1.057351587 | 5.7142166E-02 | -4.3867252E-01 | 2.0496271E+00 | -4.1722816E+00 | 1.7830192E+00 | 8.2870253E+00 | -1.3691103E+01 |
| 6 | -11520110 | -1.0235795E-01 | 6.1298243E-01 | -3.5428145E+00 | 6.6643452E+00 | -2.6991306E+00 | -1.1831486E+01 | 1.924186E+01 |
| 7 | 19.567616 | 2.0338887E-02 | -5.2475535E-01 | 3.5556845E+00 | -2.3090696E+01 | 1.0249542E+02 | -3.2829502E+02 | 7.7189672E+02 |
| 8 | -0.5370523 | -6.6262763E-02 | 1.3859617E-01 | 5.6093404E-01 | -6.2408389E+00 | 2.7327266E+01 | -7.7706797E+01 | 1.5926012E+02 |
| 9 | -1.20997709 | 7.7977661E-03 | 2.8161662E-01 | -7.1694642E-01 | 3.9361195E+00 | -1.5806584E+01 | 4.0202364E+01 | -7.1160835E+01 |
| 10 | -3.0866345 | -1.023414E-01 | 4.037266E-01 | -1.1400046E+00 | 2.9815252E+00 | -6.7855852E+00 | 1.1977567E+01 | -1.5694401E+01 |
| 11 | -1.005538473 | 1.7270034E-02 | -8.633975E-01 | 1.5067905E+00 | -1.9508506E+00 | 2.8088419E+00 | -4.155098E+00 | 4.9292954E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6019844E+03 | -9.1746701E+03 | 1.0988749E+04 | -9.3795023E+03 | 5.3948385E+03 | -1.8678213E+03 | 2.929545E+02 |
| 3 | 1.1138861E+01 | -1.6032181E+00 | 1.0428845E+01 | -4.0362147E+01 | 4.3990665E+01 | -1.9294192E+01 | 2.7252688E+00 |
| 4 | 2.5367332E+03 | -4.1061299E+03 | 4.8733606E+03 | -4.1258404E+03 | 2.3500216E+03 | -8.0309986E+02 | 1.2380897E+02 |
| 5 | 4.4178092E+00 | 2.1962515E-02 | 1.1390559E+01 | -1.2275621E+01 | -3.6992299E+00 | 1.0246153E+01 | -3.8758326E+00 |
| 6 | -4.6273549E+00 | -7.5500625E+00 | -6.992771E+00 | 2.2451172E+01 | -1.5603718E+01 | 3.5802007E+00 | 5.0385827E-02 |
| 7 | -1.3383423E+03 | 1.7046276E+03 | -1.5721436E+03 | 1.0193758E+03 | -4.3976708E+02 | 1.1314501E+02 | -1.3119466E+01 |
| 8 | -2.4088754E+02 | 2.6873216E+02 | -2.1866709E+02 | 1.2681462E+02 | -4.9961065E+01 | 1.2028841E+01 | -1.3350896E+00 |
| 9 | 9.221927E+01 | -8.8379827E+01 | 6.1746712E+01 | -3.0420638E+01 | 9.967237E+00 | -1.9426521E+00 | 1.7000005E-01 |
| 10 | 1.4992105E+01 | -1.0320218E+01 | 5.0434955E+00 | -1.7026102E+00 | 3.7684305E-01 | -4.9146549E-02 | 2.8609184E-03 |
| 11 | -4.2717184E+00 | 2.6559611E+00 | -1.1739889E+00 | 3.6091117E-01 | -7.3490494E-02 | 8.9171741E-03 | -4.8732012E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.817 | mm | 0.0153 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.201 | mm | 0.0256 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.565 | mm | 0.0685 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.666 | mm | 0.125 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.956 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.044 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.262 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
