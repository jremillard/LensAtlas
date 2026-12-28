# Wide-angle lens with freeform surfaces, 8 elements, 1.8 mm, f/1.8

- lens: US11886041B2/embodiment-3
- source: US11886041B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by CHANGZHOU RAYTECH OPTRONICS CO., LTD., from the patent "Camera optical lens".
It has 8 elements with 2 freeform surfaces (XY polynomials up to order 14) and 14 even aspheres. The
focal length is 1.8 mm at f/1.8, with a half field of 60 degrees toward the corner of the image. The
free form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.435), (53.67, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.665 | 0.565 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 7.277 | 0.756 | air | R2 in the patent |
| 3 | even asphere | 1.932 | 0.316 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 2.929 | 0.406 | air | R4 in the patent |
| 5 | sphere | infinity | -0.073 | air | S1 in the patent, stop |
| 6 | XY polynomial | 2.799 | 0.495 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | XY polynomial | -15.999 | 0.071 | air | R6 in the patent |
| 8 | even asphere | 124.684 | 0.476 | 1.5444 / 56.43 | R7 in the patent, element 4 |
| 9 | even asphere | -1.852 | 0.1 | air | R8 in the patent |
| 10 | even asphere | -11.872 | 0.24 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 5.583 | 0.171 | air | R10 in the patent |
| 12 | even asphere | -3.382 | 0.56 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | 12.834 | 0.055 | air | R12 in the patent |
| 14 | even asphere | 3.339 | 0.47 | 1.5444 / 56.43 | R13 in the patent, element 7 |
| 15 | even asphere | -1.023 | 0.04 | air | R14 in the patent |
| 16 | even asphere | 1.63 | 0.441 | 1.6032 / 28.29 | R15 in the patent, element 8 |
| 17 | even asphere | 0.665 | 0.6 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.25 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25 | 8.1991E-02 | -4.3186E-02 | 1.8381E-02 | -5.8029E-03 | 1.3120E-03 | -2.0391E-04 | 2.0573E-05 |
| 2 | -10 | 2.6488E-01 | -2.3497E-01 | 2.9289E-01 | -3.2289E-01 | 2.7152E-01 | -1.5596E-01 | 5.6895E-02 |
| 3 | -0.70411 | 5.6781E-02 | 2.9244E-01 | -1.5949E+00 | 5.5706E+00 | -1.1163E+01 | 1.2998E+01 | -8.0925E+00 |
| 4 | 9.527 | 1.1948E-01 | -1.8641E-01 | 1.3431E+00 | -3.5660E+00 | 5.0924E+00 | -2.5531E+00 | -6.8505E-01 |
| 8 | 10 | -1.3264E-01 | -2.3850E-01 | 3.4700E-01 | -6.5749E-01 | 2.5716E+00 | -4.5735E+00 | 4.0915E+00 |
| 9 | 1.114 | -4.4773E-02 | -3.1590E-01 | 1.1097E+00 | -3.1815E+00 | 6.0013E+00 | -6.3186E+00 | 3.1008E+00 |
| 10 | -10 | -2.7813E-01 | -4.3223E-01 | 1.7089E+00 | -4.6557E+00 | 8.2473E+00 | -8.5013E+00 | 4.2394E+00 |
| 11 | -7.5905 | -1.4555E-01 | -2.3038E-01 | 8.8780E-01 | -1.8345E+00 | 2.6020E+00 | -2.2720E+00 | 1.1544E+00 |
| 12 | -4.0733 | -4.5567E-02 | 2.2192E-02 | 2.8678E-02 | -4.9533E-01 | 1.2424E+00 | -1.2238E+00 | 5.4965E-01 |
| 13 | -8.1824 | 6.3738E-03 | -1.5937E+00 | 3.0050E+00 | -2.6439E+00 | 7.3367E-01 | 7.8726E-01 | -8.8181E-01 |
| 14 | 2.3574 | 4.6554E-01 | -1.4764E+00 | 2.5411E+00 | -2.8095E+00 | 1.8668E+00 | -7.0297E-01 | 1.2491E-01 |
| 15 | -0.68933 | 8.5281E-01 | -6.3474E-01 | 5.8006E-01 | -7.7626E-01 | 7.1024E-01 | -3.8162E-01 | 1.1874E-01 |
| 16 | -1.1859 | -2.3244E-01 | -3.4346E-01 | 7.9953E-01 | -7.1564E-01 | 3.5216E-01 | -1.0135E-01 | 1.6640E-02 |
| 17 | -3.8095 | -1.8671E-01 | 1.1277E-01 | -3.6965E-02 | 2.8507E-03 | 2.3484E-03 | -9.6321E-04 | 1.7061E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.2092E-06 | 3.1404E-08 |
| 2 | -1.1709E-02 | 1.0134E-03 |
| 3 | 2.0267E+00 | 0 |
| 4 | 0 | 0 |
| 8 | -1.5106E+00 | 0 |
| 9 | -3.5131E-01 | 0 |
| 10 | -6.5596E-01 | 0 |
| 11 | -3.1469E-01 | 3.5686E-02 |
| 12 | -9.4904E-02 | 0 |
| 13 | 3.5177E-01 | -5.2190E-02 |
| 14 | -2.2183E-03 | -1.4978E-03 |
| 15 | -1.9910E-02 | 1.3976E-03 |
| 16 | -1.3890E-03 | 4.1866E-05 |
| 17 | -1.5243E-05 | 5.6085E-07 |

| term | surface 6 | surface 7 |
|---|---|---|
| K | -1.7387 | -10 |
| x^4 y^0 | 4.9993E-02 | -1.5147E-01 |
| x^2 y^2 | 9.8097E-02 | -3.0329E-01 |
| x^0 y^4 | 4.8783E-02 | -1.5160E-01 |
| x^6 y^0 | 2.2121E-02 | -1.8173E-01 |
| x^4 y^2 | 7.5356E-02 | -5.4966E-01 |
| x^2 y^4 | 8.8475E-02 | -5.4599E-01 |
| x^0 y^6 | 3.3777E-02 | -1.7952E-01 |
| x^8 y^0 | -1.5502E-02 | 5.6705E-01 |
| x^6 y^2 | -9.4427E-02 | 2.3259E+00 |
| x^4 y^4 | -1.3853E-01 | 3.4261E+00 |
| x^2 y^6 | -1.4352E-01 | 2.2658E+00 |
| x^0 y^8 | -4.9336E-02 | 5.5956E-01 |
| x^10 y^0 | 3.9154E-02 | -1.0494E+00 |
| x^8 y^2 | 3.3209E-01 | -5.3847E+00 |
| x^6 y^4 | 2.5271E-01 | -1.0448E+01 |
| x^4 y^6 | 3.9219E-01 | -1.0663E+01 |
| x^2 y^8 | 1.7863E-01 | -5.2596E+00 |
| x^0 y^10 | 4.8570E-02 | -1.0464E+00 |
| x^12 y^0 | -2.5844E-02 | 1.7775E+00 |
| x^10 y^2 | -3.9123E-01 | 1.0702E+01 |
| x^8 y^4 | 1.3959E-01 | 2.6334E+01 |
| x^6 y^6 | 1.3213E-01 | 3.5841E+01 |
| x^4 y^8 | 5.2618E-01 | 2.6840E+01 |
| x^2 y^10 | 4.5336E-01 | 1.0837E+01 |
| x^0 y^12 | 8.1410E-02 | 1.8033E+00 |
| x^14 y^0 | -9.2926E-02 | -1.2082E+00 |
| x^12 y^2 | -5.1021E-01 | -8.3810E+00 |
| x^10 y^4 | -2.5380E+00 | -2.4956E+01 |
| x^8 y^6 | -3.9380E+00 | -4.2441E+01 |
| x^6 y^8 | -5.0676E+00 | -4.2579E+01 |
| x^4 y^10 | -3.4586E+00 | -2.5417E+01 |
| x^2 y^12 | -1.5398E+00 | -8.7359E+00 |
| x^0 y^14 | -2.2132E-01 | -1.2394E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.501 | mm | 0.028 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 7.556 | mm | 0.0604 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 4.402 | mm | 0.0352 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 3.345 | mm | 0.0268 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.499 | mm | 0.044 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | -4.842 | mm | 0.0387 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 1.49 | mm | 0.0119 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.238 | mm | 0.0179 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.435) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.67, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.149 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.149.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.073 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 7.625), `f_element5` (calculated -5.553): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
