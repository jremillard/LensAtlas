# Wide-angle lens with freeform surfaces, 7 elements, 1.762 mm, f/1.85

- lens: US11966017B2/embodiment-4
- source: US11966017B2
- example: Embodiment 4, tables 10, 11, 12
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.762
- f_number: 1.85
- half_field_deg: 60.585
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.762 mm at f/1.85, with a half field of 60.585 degrees toward the corner of the image.
The free form corrects the distortion of the rectangular image, so x, y and the diagonal are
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
- Stop: surface 3.
- Entrance pupil diameter 0.952.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.045), (53.27, 0), (54.825, 46.7808).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -108.885 | 0.375 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 1.587 | 1.48 | air | R2 in the patent |
| 3 | sphere | infinity | -0.067 | air | S1 in the patent, stop |
| 4 | even asphere | 2.112 | 0.709 | 1.5444 / 56.43 | R3 in the patent, element 2 |
| 5 | even asphere | -1.629 | 0.04 | air | R4 in the patent |
| 6 | even asphere | -4.436 | 0.311 | 1.566 / 37.7 | R5 in the patent, element 3 |
| 7 | even asphere | -38.35 | 0.384 | air | R6 in the patent |
| 8 | even asphere | 13.902 | 0.25 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 2.28 | 0.065 | air | R8 in the patent |
| 10 | even asphere | 4.391 | 0.565 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -4.583 | 0.275 | air | R10 in the patent |
| 12 | even asphere | -3.27 | 0.733 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.034 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.133 | 0.35 | 1.68 / 18.4 | R13 in the patent, element 7 |
| 15 | even asphere | 0.689 | 0.7 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.29 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.092529 | 1.2064E-02 | 1.2192E-01 | -9.3745E-01 | 4.4100E+00 | -1.2599E+01 | 2.2308E+01 | -2.4156E+01 |
| 5 | -9.9802 | 4.1828E-01 | -2.4504E+00 | 1.0021E+01 | -2.9263E+01 | 5.9723E+01 | -8.2166E+01 | 7.1760E+01 |
| 6 | -10 | 5.6960E-01 | -3.0291E+00 | 1.1428E+01 | -3.1951E+01 | 6.2241E+01 | -8.1148E+01 | 6.6532E+01 |
| 7 | 10 | -2.0580E-01 | -7.1640E-02 | 2.1370E-01 | -1.2994E-01 | -5.1935E-01 | 1.6807E+00 | -2.3182E+00 |
| 8 | -10 | -4.2236E-01 | 3.5270E-01 | -1.4210E+00 | 3.3066E+00 | -3.9780E+00 | 2.8024E+00 | -1.2133E+00 |
| 9 | 0.81312 | -4.6387E-01 | 1.0783E+00 | -2.5105E+00 | 4.1256E+00 | -4.4836E+00 | 3.1826E+00 | -1.4251E+00 |
| 10 | 3.9158 | -2.4030E-01 | 9.1982E-01 | -1.9132E+00 | 2.4618E+00 | -2.1127E+00 | 1.2154E+00 | -4.5797E-01 |
| 11 | -2.988 | 2.3256E-02 | 5.8737E-02 | -2.2202E-01 | 4.8734E-01 | -6.3357E-01 | 4.6509E-01 | -1.9378E-01 |
| 12 | 0.4265 | 1.8112E-01 | -2.3417E-01 | 2.4580E-01 | -1.1535E-01 | -5.3337E-04 | 2.6449E-02 | -1.2737E-02 |
| 13 | -3.6635 | -9.3692E-02 | 3.7181E-02 | 6.9696E-02 | -1.5283E-01 | 1.7872E-01 | -1.0846E-01 | 3.4716E-02 |
| 14 | -2.1462 | -3.1097E-01 | 1.7302E-01 | -9.7515E-02 | 8.4422E-02 | -6.3100E-02 | 2.8829E-02 | -7.5946E-03 |
| 15 | -2.922 | -1.8267E-01 | 8.1181E-02 | -1.0213E-02 | -9.0149E-03 | 5.3225E-03 | -1.3385E-03 | 1.7954E-04 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 1.4725E+01 | -3.9102E+00 |
| 5 | -3.5689E+01 | 7.6381E+00 |
| 6 | -3.0745E+01 | 6.0847E+00 |
| 7 | 1.5564E+00 | -3.9407E-01 |
| 8 | 3.0070E-01 | -3.3557E-02 |
| 9 | 3.6590E-01 | -4.1236E-02 |
| 10 | 1.0483E-01 | -1.1290E-02 |
| 11 | 4.2458E-02 | -3.6628E-03 |
| 12 | 2.6342E-03 | -2.1407E-04 |
| 13 | -5.6337E-03 | 3.6690E-04 |
| 14 | 1.0716E-03 | -6.2928E-05 |
| 15 | -1.2412E-05 | 3.4366E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | 8.5514 | 0.63621 |
| x^4 y^0 | 1.8425E-01 | 2.3120E-01 |
| x^2 y^2 | 3.6799E-01 | 4.6297E-01 |
| x^0 y^4 | 1.8448E-01 | 2.3190E-01 |
| x^6 y^0 | -1.7820E-01 | -9.8597E-03 |
| x^4 y^2 | -5.3495E-01 | -3.4295E-02 |
| x^2 y^4 | -5.3422E-01 | -3.9723E-02 |
| x^0 y^6 | -1.7804E-01 | -9.8636E-03 |
| x^8 y^0 | 1.4621E-01 | -5.4184E-01 |
| x^6 y^2 | 5.8551E-01 | -2.1631E+00 |
| x^4 y^4 | 8.7726E-01 | -3.2303E+00 |
| x^2 y^6 | 5.8475E-01 | -2.1333E+00 |
| x^0 y^8 | 1.4591E-01 | -5.4254E-01 |
| x^10 y^0 | -9.3094E-02 | 1.7258E+00 |
| x^8 y^2 | -4.6563E-01 | 8.6236E+00 |
| x^6 y^4 | -9.3109E-01 | 1.7228E+01 |
| x^4 y^6 | -9.3082E-01 | 1.7200E+01 |
| x^2 y^8 | -4.6544E-01 | 8.5905E+00 |
| x^0 y^10 | -9.3050E-02 | 1.7268E+00 |
| x^12 y^0 | 4.2350E-02 | -2.8286E+00 |
| x^10 y^2 | 2.5406E-01 | -1.6957E+01 |
| x^8 y^4 | 6.3522E-01 | -4.2411E+01 |
| x^6 y^6 | 8.4689E-01 | -5.6490E+01 |
| x^4 y^8 | 6.3526E-01 | -4.2385E+01 |
| x^2 y^10 | 2.5413E-01 | -1.6965E+01 |
| x^0 y^12 | 4.2383E-02 | -2.8329E+00 |
| x^14 y^0 | -1.3246E-02 | 2.7650E+00 |
| x^12 y^2 | -9.2699E-02 | 1.9361E+01 |
| x^10 y^4 | -2.7817E-01 | 5.8102E+01 |
| x^8 y^6 | -4.6355E-01 | 9.6844E+01 |
| x^6 y^8 | -4.6367E-01 | 9.6736E+01 |
| x^4 y^10 | -2.7813E-01 | 5.8085E+01 |
| x^2 y^12 | -9.2760E-02 | 1.9353E+01 |
| x^0 y^14 | -1.3240E-02 | 2.7661E+00 |
| x^16 y^0 | 2.6871E-03 | -1.5981E+00 |
| x^14 y^2 | 2.1499E-02 | -1.2809E+01 |
| x^12 y^4 | 7.5263E-02 | -4.4832E+01 |
| x^10 y^6 | 1.5050E-01 | -8.9633E+01 |
| x^8 y^8 | 1.8812E-01 | -1.1214E+02 |
| x^6 y^10 | 1.5053E-01 | -8.9400E+01 |
| x^4 y^12 | 7.5228E-02 | -4.4740E+01 |
| x^2 y^14 | 2.1488E-02 | -1.2792E+01 |
| x^0 y^16 | 2.6823E-03 | -1.5975E+00 |
| x^18 y^0 | -3.1667E-04 | 4.8742E-01 |
| x^16 y^2 | -2.8550E-03 | 4.3973E+00 |
| x^14 y^4 | -1.1408E-02 | 1.7598E+01 |
| x^12 y^6 | -2.6616E-02 | 4.0860E+01 |
| x^10 y^8 | -3.9991E-02 | 6.1742E+01 |
| x^8 y^10 | -3.9881E-02 | 6.1210E+01 |
| x^6 y^12 | -2.6638E-02 | 4.0734E+01 |
| x^4 y^14 | -1.1411E-02 | 1.7535E+01 |
| x^2 y^16 | -2.8324E-03 | 4.4492E+00 |
| x^0 y^18 | -3.1698E-04 | 4.9908E-01 |
| x^20 y^0 | 1.6391E-05 | -6.0883E-02 |
| x^18 y^2 | 1.6493E-04 | -6.1045E-01 |
| x^16 y^4 | 7.3819E-04 | -2.7557E+00 |
| x^14 y^6 | 1.9755E-03 | -7.0878E+00 |
| x^12 y^8 | 3.4516E-03 | -1.3173E+01 |
| x^10 y^10 | 4.1470E-03 | -1.4859E+01 |
| x^8 y^12 | 3.4536E-03 | -1.2695E+01 |
| x^6 y^14 | 1.9693E-03 | -7.1516E+00 |
| x^4 y^16 | 7.4078E-04 | -2.7818E+00 |
| x^2 y^18 | 1.5902E-04 | -6.5857E-01 |
| x^0 y^20 | 1.6330E-05 | -7.0797E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.762 | mm | 0.00705 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -2.86 | mm | 0.0229 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 1.81 | mm | 0.0145 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | -8.85 | mm | 0.0708 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -4.01 | mm | 0.0321 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 4.199 | mm | 0.0336 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 2.481 | mm | 0.0198 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -3.764 | mm | 0.0301 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.045) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.27, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.825, 46.7808) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.71 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.71.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.067 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element4` (calculated -4.046), `f_element7` (calculated -3.797): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
