# Wide-angle lens with freeform surfaces, 7 elements, 3.461 mm, f/2.24

- lens: US12001081B2/embodiment-3
- source: US12001081B2
- example: Embodiment 3, tables 9, 10, 11, 12
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.461
- f_number: 2.24
- half_field_deg: 56.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Changzhou Raytech Optronics Co., Ltd., from the patent "Camera optical lens".
It has 7 elements with one freeform surface (XY polynomial up to order 20) and 13 even aspheres. The
focal length is 3.461 mm at f/2.24, with a half field of 56.3 degrees toward the corner of the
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
- Stop: surface 3.
- Entrance pupil diameter 1.5451.
- Fields, field angle in deg as (x, y): (0, 0), (50.1838, 41.9765).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | infinity | 0.384 | 1.544 / 56.03 | S1 in the patent, element 1 |
| 2 | even asphere | 11.3375 | 0.821 | air | S2 in the patent |
| 3 | sphere | infinity | 0.143 | air | STOP in the patent, stop |
| 4 | even asphere | 16.2347 | 0.785 | 1.535 / 55.69 | S3 in the patent, element 2 |
| 5 | even asphere | -2.6971 | 0.031 | air | S4 in the patent |
| 6 | even asphere | -10.1404 | 0.616 | 1.544 / 56.03 | S5 in the patent, element 3 |
| 7 | even asphere | -10.0176 | 0.37 | air | S6 in the patent |
| 8 | even asphere | -12.3457 | 0.35 | 1.67 / 19.39 | S7 in the patent, element 4 |
| 9 | even asphere | 45.6188 | 0.201 | air | S8 in the patent |
| 10 | even asphere | infinity | 0.832 | 1.544 / 56.03 | S9 in the patent, element 5 |
| 11 | even asphere | -3.55833 | 0.05 | air | S10 in the patent |
| 12 | even asphere | 2.7535 | 0.4 | 1.67 / 19.39 | S11 in the patent, element 6 |
| 13 | even asphere | 3.35128 | 0.502 | air | S12 in the patent |
| 14 | even asphere | 1.37438 | 0.45 | 1.615 / 25.94 | S13 in the patent, element 7 |
| 15 | XY polynomial | 0.91063 | 0.878 | air | S14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.517 / 64.2 | S15 in the patent |
| 17 | sphere | infinity | 0.261 | air | S16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.9705E-02 | -4.1812E-02 | 4.8785E-02 | -4.7619E-02 | 3.2787E-02 | -1.4344E-02 | 3.7438E-03 |
| 2 | 0 | 1.1378E-01 | -9.9048E-02 | 2.6003E-01 | -5.0984E-01 | 6.6826E-01 | -5.5272E-01 | 2.7773E-01 |
| 4 | 0 | -4.3338E-02 | -2.7617E-02 | 1.1286E-02 | -9.4678E-02 | 7.1110E-02 | 2.4837E-01 | -7.1077E-01 |
| 5 | 0 | 4.8592E-02 | -2.4369E-01 | 1.4000E-01 | 2.7391E-01 | -7.5597E-01 | 8.5540E-01 | -5.4037E-01 |
| 6 | 0 | 9.7252E-02 | -2.7184E-01 | 3.3679E-01 | -2.9166E-01 | 1.7257E-01 | -6.8308E-02 | 1.8337E-02 |
| 7 | 32.489 | -3.8008E-02 | 2.7842E-02 | -5.5973E-02 | 2.8600E-02 | -2.0539E-03 | -8.2688E-03 | 6.8493E-03 |
| 8 | 0 | -5.9805E-02 | -1.5179E-01 | 3.1442E-01 | -3.4827E-01 | 2.4180E-01 | -1.0349E-01 | 2.6516E-02 |
| 9 | 0 | 4.8507E-02 | -2.3055E-01 | 3.0106E-01 | -2.6198E-01 | 1.5714E-01 | -6.0863E-02 | 1.4407E-02 |
| 10 | 0 | 9.7373E-02 | -3.8954E-02 | -2.6656E-02 | 4.0623E-02 | -2.5747E-02 | 9.7278E-03 | -2.2137E-03 |
| 11 | -6.0879 | -6.0521E-02 | 1.2914E-01 | -1.1591E-01 | 6.4195E-02 | -2.4856E-02 | 6.5847E-03 | -1.0971E-03 |
| 12 | -3.7834 | 1.0590E-01 | -6.9545E-02 | 7.8939E-03 | 3.9228E-03 | -2.0675E-03 | 4.5649E-04 | -5.5343E-05 |
| 13 | 0.063893 | 1.7695E-01 | -1.6481E-01 | 6.6017E-02 | -1.7098E-02 | 3.0193E-03 | -3.5506E-04 | 2.6275E-05 |
| 14 | -4.8279 | -5.2025E-02 | -4.6439E-02 | 2.8165E-02 | -6.9781E-03 | 9.9723E-04 | -8.8803E-05 | 4.8966E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -5.1208E-04 | 2.5921E-05 |
| 2 | -7.6887E-02 | 8.8877E-03 |
| 4 | 6.8887E-01 | -2.4533E-01 |
| 5 | 1.8634E-01 | -2.7626E-02 |
| 6 | -3.0382E-03 | 2.2453E-04 |
| 7 | -2.4125E-03 | 3.3248E-04 |
| 8 | -3.7397E-03 | 2.2398E-04 |
| 9 | -1.8991E-03 | 1.0735E-04 |
| 10 | 2.7915E-04 | -1.5053E-05 |
| 11 | 1.0159E-04 | -3.9605E-06 |
| 12 | 3.8184E-06 | -1.2657E-07 |
| 13 | -1.0990E-06 | 1.9684E-08 |
| 14 | -1.5384E-07 | 2.1121E-09 |

| term | surface 15 |
|---|---|
| K | -2.7337 |
| x^4 y^0 | -9.6055E-02 |
| x^2 y^2 | -1.9210E-01 |
| x^0 y^4 | -9.6038E-02 |
| x^6 y^0 | 2.1397E-02 |
| x^4 y^2 | 6.4204E-02 |
| x^2 y^4 | 6.4253E-02 |
| x^0 y^6 | 2.1392E-02 |
| x^8 y^0 | -1.8667E-03 |
| x^6 y^2 | -7.4634E-03 |
| x^4 y^4 | -1.1263E-02 |
| x^2 y^6 | -7.4610E-03 |
| x^0 y^8 | -1.8657E-03 |
| x^10 y^0 | -1.1200E-04 |
| x^8 y^2 | -5.6216E-04 |
| x^6 y^4 | -1.1039E-03 |
| x^4 y^6 | -1.1165E-03 |
| x^2 y^8 | -5.6333E-04 |
| x^0 y^10 | -1.1221E-04 |
| x^12 y^0 | 4.3869E-05 |
| x^10 y^2 | 2.6328E-04 |
| x^8 y^4 | 6.5640E-04 |
| x^6 y^6 | 8.7610E-04 |
| x^4 y^8 | 6.5822E-04 |
| x^2 y^10 | 2.6330E-04 |
| x^0 y^12 | 4.3896E-05 |
| x^14 y^0 | -4.6858E-06 |
| x^12 y^2 | -3.2777E-05 |
| x^10 y^4 | -9.8287E-05 |
| x^8 y^6 | -1.6398E-04 |
| x^6 y^8 | -1.6385E-04 |
| x^4 y^10 | -9.8371E-05 |
| x^2 y^12 | -3.2774E-05 |
| x^0 y^14 | -4.6876E-06 |
| x^16 y^0 | 2.5875E-07 |
| x^14 y^2 | 2.0693E-06 |
| x^12 y^4 | 7.2430E-06 |
| x^10 y^6 | 1.4480E-05 |
| x^8 y^8 | 1.8110E-05 |
| x^6 y^10 | 1.4483E-05 |
| x^4 y^12 | 7.2434E-06 |
| x^2 y^14 | 2.0695E-06 |
| x^0 y^16 | 2.5880E-07 |
| x^18 y^0 | -7.4871E-09 |
| x^16 y^2 | -6.7516E-08 |
| x^14 y^4 | -2.7005E-07 |
| x^12 y^6 | -6.2805E-07 |
| x^10 y^8 | -9.4072E-07 |
| x^8 y^10 | -9.4567E-07 |
| x^6 y^12 | -6.3044E-07 |
| x^4 y^14 | -2.6949E-07 |
| x^2 y^16 | -6.7550E-08 |
| x^0 y^18 | -7.4865E-09 |
| x^20 y^0 | 8.9839E-11 |
| x^18 y^2 | 9.0468E-10 |
| x^16 y^4 | 4.0661E-09 |
| x^14 y^6 | 1.0797E-08 |
| x^12 y^8 | 1.8659E-08 |
| x^10 y^10 | 2.2713E-08 |
| x^8 y^12 | 1.9003E-08 |
| x^6 y^14 | 1.0905E-08 |
| x^4 y^16 | 4.0160E-09 |
| x^2 y^18 | 9.0579E-10 |
| x^0 y^20 | 8.9794E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.461 | mm | 0.0138 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -20.589 | mm | 0.165 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 4.336 | mm | 0.0347 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 540.032 | mm | 4.32 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -13.946 | mm | 0.112 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 6.462 | mm | 0.0517 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 17.429 | mm | 0.139 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -6.839 | mm | 0.0547 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (50.1838, 41.9765) deg | 5.2 | mm | 0.104 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.284 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.284.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Doubtful value** `f_element1`: printed -20.589, calculated -20.84. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element2`: printed 4.336, calculated 4.386. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element3`: printed 540.032, calculated 549.5. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element4`: printed -13.946, calculated -14.47. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element5`: printed 6.462, calculated 6.541. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element6`: printed 17.429, calculated 18.16. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- **Doubtful value** `f_element7`: printed -6.839, calculated -6.96. The rounding of the printed
  radii and indices, or a misprint in the list of focal lengths, may explain it.
- A second AI has not compared this file yet.
