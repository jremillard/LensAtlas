# Miniature camera lens with freeform surfaces, 6 elements, 4.194 mm, f/1.85

- lens: US11733482B2/embodiment-4
- source: US11733482B2
- example: Embodiment 4, tables 10, 11, 12
- type: miniature camera lens
- elements: 6
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.194
- f_number: 1.85
- half_field_deg: 41.035
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 6 elements with 2 freeform surfaces (XY polynomials up to order 20) and 10 even aspheres. The
focal length is 4.194 mm at f/1.85, with a half field of 41.035 degrees toward the corner of the
image. The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.267.
- Fields, field angle in deg as (x, y): (0, 0), (0, 30.2), (34.695, 0), (33.7678, 29.1261).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.349 | air | S1 in the patent, stop |
| 2 | even asphere | 1.748 | 0.758 | 1.5357 / 74.64 | R1 in the patent, element 1 |
| 3 | even asphere | 4.55 | 0.136 | air | R2 in the patent |
| 4 | even asphere | 7.38 | 0.209 | 1.67 / 19.39 | R3 in the patent, element 2 |
| 5 | even asphere | 5.258 | 0.305 | air | R4 in the patent |
| 6 | even asphere | -75.183 | 0.386 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -117.196 | 0.139 | air | R6 in the patent |
| 8 | even asphere | 3.534 | 0.229 | 1.6153 / 25.94 | R7 in the patent, element 4 |
| 9 | even asphere | 3.094 | 0.39 | air | R8 in the patent |
| 10 | even asphere | 6.601 | 0.771 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -2.054 | 0.485 | air | R10 in the patent |
| 12 | XY polynomial | -3.401 | 0.434 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | XY polynomial | 2.128 | 0.462 | air | R12 in the patent |
| 14 | sphere | infinity | 0.11 | 1.5168 / 64.17 | R13 in the patent |
| 15 | sphere | infinity | 0.315 | air | R14 in the patent, to the image |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21581 | 7.4888E-03 | 5.0196E-03 | -2.5666E-02 | 8.1547E-02 | -1.4291E-01 | 1.4806E-01 | -8.9839E-02 |
| 3 | 8.3848 | -6.6879E-02 | 6.5398E-02 | -1.3683E-01 | 1.1780E-02 | 4.3811E-01 | -8.1121E-01 | 6.9296E-01 |
| 4 | -5.2556 | -8.8735E-02 | 4.0398E-02 | 1.0591E-01 | -4.0845E-01 | 9.4118E-01 | -1.1919E+00 | 8.5114E-01 |
| 5 | 22.147 | -6.8777E-02 | 9.9446E-03 | 2.3382E-01 | -1.1083E+00 | 3.4374E+00 | -6.4395E+00 | 7.0803E+00 |
| 6 | 4765.9 | -6.4343E-02 | 1.1800E-01 | -8.1600E-01 | 2.1806E+00 | -3.1054E+00 | 1.6646E+00 | 1.0053E+00 |
| 7 | 5000.1 | -1.8238E-01 | 2.6558E-01 | -5.1721E-01 | 6.0026E-01 | -3.2281E-01 | -2.5180E-01 | 5.5880E-01 |
| 8 | -76.769 | -2.8378E-01 | 1.6368E-01 | 1.7308E-01 | -8.5301E-01 | 1.4373E+00 | -1.3360E+00 | 7.3124E-01 |
| 9 | -52.722 | -1.8502E-01 | -1.1373E-02 | 2.5163E-01 | -4.4092E-01 | 4.2624E-01 | -2.3605E-01 | 7.4227E-02 |
| 10 | -38.287 | 1.0135E-02 | -4.8598E-02 | 6.6054E-02 | -6.1848E-02 | 3.5987E-02 | -1.3125E-02 | 2.8217E-03 |
| 11 | -1.3738 | 8.0829E-02 | -6.4362E-02 | 7.2669E-02 | -5.1599E-02 | 2.2582E-02 | -6.4525E-03 | 1.1715E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.9276E-02 | -4.0012E-03 |
| 3 | -2.9534E-01 | 4.8666E-02 |
| 4 | -3.2223E-01 | 4.8541E-02 |
| 5 | -4.2075E+00 | 1.0419E+00 |
| 6 | -1.7036E+00 | 6.1658E-01 |
| 7 | -3.5764E-01 | 8.1826E-02 |
| 8 | -2.2217E-01 | 2.8794E-02 |
| 9 | -1.2384E-02 | 8.5413E-04 |
| 10 | -3.2516E-04 | 1.5893E-05 |
| 11 | -1.2201E-04 | 5.5259E-06 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | -0.395 | -12.4 |
| x^4 y^0 | -1.4414E-01 | -9.0912E-02 |
| x^2 y^2 | -2.8809E-01 | -1.8179E-01 |
| x^0 y^4 | -1.4394E-01 | -9.0565E-02 |
| x^6 y^0 | 7.9547E-02 | 5.3720E-02 |
| x^4 y^2 | 2.3817E-01 | 1.6119E-01 |
| x^2 y^4 | 2.3778E-01 | 1.6096E-01 |
| x^0 y^6 | 7.9306E-02 | 5.3579E-02 |
| x^8 y^0 | -2.3822E-02 | -2.4884E-02 |
| x^6 y^2 | -9.5557E-02 | -9.9532E-02 |
| x^4 y^4 | -1.4302E-01 | -1.4939E-01 |
| x^2 y^6 | -9.5376E-02 | -9.9510E-02 |
| x^0 y^8 | -2.3862E-02 | -2.4888E-02 |
| x^10 y^0 | 5.1761E-03 | 8.1640E-03 |
| x^8 y^2 | 2.5896E-02 | 4.0799E-02 |
| x^6 y^4 | 5.1826E-02 | 8.1613E-02 |
| x^4 y^6 | 5.1748E-02 | 8.1620E-02 |
| x^2 y^8 | 2.5939E-02 | 4.0803E-02 |
| x^0 y^10 | 5.1718E-03 | 8.1621E-03 |
| x^12 y^0 | -8.1073E-04 | -1.8155E-03 |
| x^10 y^2 | -4.8619E-03 | -1.0896E-02 |
| x^8 y^4 | -1.2200E-02 | -2.7235E-02 |
| x^6 y^6 | -1.6205E-02 | -3.6318E-02 |
| x^4 y^8 | -1.2181E-02 | -2.7237E-02 |
| x^2 y^10 | -4.8635E-03 | -1.0895E-02 |
| x^0 y^12 | -8.1030E-04 | -1.8158E-03 |
| x^14 y^0 | 8.7196E-05 | 2.6083E-04 |
| x^12 y^2 | 6.1408E-04 | 1.8260E-03 |
| x^10 y^4 | 1.8427E-03 | 5.4779E-03 |
| x^8 y^6 | 3.0689E-03 | 9.1302E-03 |
| x^6 y^8 | 3.0708E-03 | 9.1301E-03 |
| x^4 y^10 | 1.8432E-03 | 5.4780E-03 |
| x^2 y^12 | 6.1341E-04 | 1.8260E-03 |
| x^0 y^14 | 8.7739E-05 | 2.6084E-04 |
| x^16 y^0 | -6.2234E-06 | -2.2869E-05 |
| x^14 y^2 | -4.9274E-05 | -1.8288E-04 |
| x^12 y^4 | -1.7201E-04 | -6.4013E-04 |
| x^10 y^6 | -3.4481E-04 | -1.2803E-03 |
| x^8 y^8 | -4.3205E-04 | -1.6004E-03 |
| x^6 y^10 | -3.4466E-04 | -1.2802E-03 |
| x^4 y^12 | -1.7301E-04 | -6.4015E-04 |
| x^2 y^14 | -4.9475E-05 | -1.8288E-04 |
| x^0 y^16 | -6.1680E-06 | -2.2864E-05 |
| x^18 y^0 | 2.5428E-07 | 1.1059E-06 |
| x^16 y^2 | 2.3210E-06 | 9.9606E-06 |
| x^14 y^4 | 9.2572E-06 | 3.9839E-05 |
| x^12 y^6 | 2.1355E-05 | 9.2954E-05 |
| x^10 y^8 | 3.2275E-05 | 1.3943E-04 |
| x^8 y^10 | 3.2183E-05 | 1.3943E-04 |
| x^6 y^12 | 2.1431E-05 | 9.2960E-05 |
| x^4 y^14 | 9.2261E-06 | 3.9836E-05 |
| x^2 y^16 | 2.2847E-06 | 9.9617E-06 |
| x^0 y^18 | 2.5468E-07 | 1.1064E-06 |
| x^20 y^0 | -2.1689E-09 | -2.2531E-08 |
| x^18 y^2 | -5.6368E-08 | -2.2659E-07 |
| x^16 y^4 | -2.2603E-07 | -1.0188E-06 |
| x^14 y^6 | -5.8291E-07 | -2.7149E-06 |
| x^12 y^8 | -1.0384E-06 | -4.7504E-06 |
| x^10 y^10 | -1.2166E-06 | -5.7035E-06 |
| x^8 y^12 | -1.0311E-06 | -4.7515E-06 |
| x^6 y^14 | -5.7897E-07 | -2.7162E-06 |
| x^4 y^16 | -2.2038E-07 | -1.0193E-06 |
| x^2 y^18 | -4.3870E-08 | -2.2651E-07 |
| x^0 y^20 | -4.8186E-09 | -2.2600E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.194 | mm | 0.0168 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 4.824 | mm | 0.0386 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -28.08 | mm | 0.225 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -384.848 | mm | 3.08 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -50.002 | mm | 0.4 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 2.958 | mm | 0.0237 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -2.33 | mm | 0.0186 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 30.2) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (34.695, 0) deg | 3 | mm | 0.06 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (33.7678, 29.1261) deg | 3.905 | mm | 0.0781 | printed | tables and text next to them |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.349 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f` (calculated 4.211), `f_element2` (calculated -28.42): the focal lengths of
  this patent do not belong to the d line, although the table gives indices without naming another
  line. With the indices at 0.5461 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
