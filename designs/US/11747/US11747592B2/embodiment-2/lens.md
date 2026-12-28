# Miniature camera lens with freeform surfaces, 5 elements, 5.909 mm, f/2.4

- lens: US11747592B2/embodiment-2
- source: US11747592B2
- example: Embodiment 2, tables 4, 5, 6
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.909
- f_number: 2.4
- half_field_deg: 22.575
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 5.909 mm at f/2.4, with a half field of 22.575 degrees toward the corner of the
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
- Entrance pupil diameter 2.462.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.14), (18.465, 0), (18.397, 14.0065).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.45 | air | S1 in the patent, stop |
| 2 | XY polynomial | 1.815 | 0.943 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | XY polynomial | -12.038 | 0.346 | air | R2 in the patent |
| 4 | even asphere | -5.986 | 0.221 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 3.144 | 0.52 | air | R4 in the patent |
| 6 | even asphere | 6.766 | 0.488 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -14.168 | 0.796 | air | R6 in the patent |
| 8 | even asphere | 6.289 | 0.389 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | 3.947 | 0.812 | air | R8 in the patent |
| 10 | even asphere | -3.485 | 0.686 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -14.912 | 0.238 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.205 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 22.97 | 7.4824E-02 | 8.3218E-03 | -2.6219E-02 | -2.7523E-03 | 9.3063E-03 | 1.7411E-03 | 2.2785E-04 |
| 5 | 3.7833 | 9.0719E-03 | 7.5367E-02 | -6.3869E-02 | -5.4545E-03 | 2.2160E-02 | 6.6682E-03 | -5.1567E-03 |
| 6 | -115.65 | -3.6338E-02 | 2.7447E-02 | 7.3803E-03 | 3.6628E-03 | -5.4195E-03 | -2.1801E-03 | 2.0211E-03 |
| 7 | 74.254 | -8.1618E-02 | 5.4335E-02 | -1.3784E-02 | 3.8786E-03 | 2.5668E-03 | -2.5285E-03 | 8.4228E-04 |
| 8 | 15.02 | -1.7779E-01 | 2.1876E-02 | 6.8388E-03 | -5.8170E-03 | 3.7598E-03 | -1.9016E-03 | 2.7550E-04 |
| 9 | 2.5314 | -1.2269E-01 | 2.5836E-02 | 1.9606E-03 | -6.8207E-04 | -6.1865E-04 | 2.3825E-04 | -5.5462E-05 |
| 10 | 0.61968 | -8.2418E-03 | 8.1733E-03 | -1.4432E-03 | -1.5743E-04 | 7.2566E-05 | 2.1616E-05 | -3.9777E-06 |
| 11 | -573.12 | -5.3348E-02 | 1.3538E-02 | -2.4620E-03 | 1.0048E-04 | 6.9268E-06 | -2.2536E-06 | 7.0180E-07 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -9.4155E-04 | -2.2348E-04 |
| 5 | -1.3876E-03 | -6.0708E-04 |
| 6 | 9.6484E-04 | -7.3917E-04 |
| 7 | -2.9673E-04 | -1.2095E-05 |
| 8 | -6.4389E-05 | -2.4361E-05 |
| 9 | 2.1117E-05 | -4.0841E-06 |
| 10 | 4.5347E-07 | -1.6795E-07 |
| 11 | -6.8666E-09 | -1.3896E-09 |

| term | surface 2 | surface 3 |
|---|---|---|
| K | 0.012077 | 86.344 |
| x^4 y^0 | -1.4530E-03 | 3.6245E-02 |
| x^2 y^2 | -2.8986E-03 | 7.2422E-02 |
| x^0 y^4 | -1.3815E-03 | 3.6511E-02 |
| x^6 y^0 | 3.1071E-03 | -6.9969E-03 |
| x^4 y^2 | 9.4180E-03 | -2.0900E-02 |
| x^2 y^4 | 9.2281E-03 | -2.1280E-02 |
| x^0 y^6 | 3.1925E-03 | -7.1514E-03 |
| x^8 y^0 | -4.7611E-03 | 9.5034E-03 |
| x^6 y^2 | -1.8828E-02 | 3.8014E-02 |
| x^4 y^4 | -2.8878E-02 | 5.7372E-02 |
| x^2 y^6 | -1.8743E-02 | 3.7835E-02 |
| x^0 y^8 | -4.7625E-03 | 9.5061E-03 |
| x^10 y^0 | 4.6787E-03 | -3.2340E-03 |
| x^8 y^2 | 2.3522E-02 | -1.6147E-02 |
| x^6 y^4 | 4.6754E-02 | -3.2682E-02 |
| x^4 y^6 | 4.6653E-02 | -3.1903E-02 |
| x^2 y^8 | 2.3582E-02 | -1.5912E-02 |
| x^0 y^10 | 4.6551E-03 | -3.1940E-03 |
| x^12 y^0 | -1.2757E-03 | -1.9297E-03 |
| x^10 y^2 | -7.7020E-03 | -1.1370E-02 |
| x^8 y^4 | -1.9134E-02 | -2.8920E-02 |
| x^6 y^6 | -2.5626E-02 | -3.7804E-02 |
| x^4 y^8 | -1.9325E-02 | -2.8393E-02 |
| x^2 y^10 | -7.6795E-03 | -1.1146E-02 |
| x^0 y^12 | -1.2940E-03 | -1.8917E-03 |
| x^14 y^0 | -4.8900E-04 | -9.3261E-04 |
| x^12 y^2 | -3.5806E-03 | -6.3196E-03 |
| x^10 y^4 | -1.0356E-02 | -2.0425E-02 |
| x^8 y^6 | -1.7423E-02 | -3.2816E-02 |
| x^6 y^8 | -1.7499E-02 | -3.1890E-02 |
| x^4 y^10 | -1.0571E-02 | -2.0656E-02 |
| x^2 y^12 | -3.5665E-03 | -6.1049E-03 |
| x^0 y^14 | -4.9389E-04 | -9.4569E-04 |
| x^16 y^0 | 2.4987E-04 | 1.4817E-03 |
| x^14 y^2 | 1.8619E-03 | 1.2170E-02 |
| x^12 y^4 | 6.8403E-03 | 4.0168E-02 |
| x^10 y^6 | 1.3359E-02 | 8.2139E-02 |
| x^8 y^8 | 1.7020E-02 | 1.0184E-01 |
| x^6 y^10 | 1.3674E-02 | 8.2536E-02 |
| x^4 y^12 | 6.7272E-03 | 3.8049E-02 |
| x^2 y^14 | 1.8266E-03 | 1.2006E-02 |
| x^0 y^16 | 2.5056E-04 | 1.4337E-03 |
| x^18 y^0 | 7.4138E-05 | 8.9589E-04 |
| x^16 y^2 | 6.6724E-04 | 8.0630E-03 |
| x^14 y^4 | 2.9204E-03 | 3.0832E-02 |
| x^12 y^6 | 6.3660E-03 | 7.4217E-02 |
| x^10 y^8 | 9.7889E-03 | 1.0879E-01 |
| x^8 y^10 | 9.7040E-03 | 1.1126E-01 |
| x^6 y^12 | 6.6948E-03 | 7.3463E-02 |
| x^4 y^14 | 2.6213E-03 | 2.8938E-02 |
| x^2 y^16 | 6.5685E-04 | 7.8698E-03 |
| x^0 y^18 | 8.1623E-05 | 8.5633E-04 |
| x^20 y^0 | -4.3259E-05 | -6.2046E-04 |
| x^18 y^2 | -3.5177E-04 | -6.4826E-03 |
| x^16 y^4 | -1.8384E-03 | -2.6857E-02 |
| x^14 y^6 | -5.4783E-03 | -7.0262E-02 |
| x^12 y^8 | -7.7753E-03 | -1.3167E-01 |
| x^10 y^10 | -1.1514E-02 | -1.4560E-01 |
| x^8 y^12 | -7.6510E-03 | -1.3243E-01 |
| x^6 y^14 | -5.2119E-03 | -6.8289E-02 |
| x^4 y^16 | -1.5852E-03 | -2.4798E-02 |
| x^2 y^18 | -3.5510E-04 | -6.4393E-03 |
| x^0 y^20 | -4.5926E-05 | -5.8239E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.909 | mm | 0.0236 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.957 | mm | 0.0237 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -3.054 | mm | 0.0244 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.914 | mm | 0.0553 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -20.601 | mm | 0.165 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.498 | mm | 0.068 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 14.14) deg | 1.5 | mm | 0.03 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (18.465, 0) deg | 2 | mm | 0.04 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (18.397, 14.0065) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.854 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.854.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.45 mm behind the vertex of the surface after it, inside its curve. That is why its
  thickness is negative.
- **Doubtful values** `f_element2` (calculated -3.089), `f_element3` (calculated 6.993): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
