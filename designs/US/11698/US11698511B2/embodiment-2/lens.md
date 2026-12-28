# Wide-angle lens with freeform surfaces, 7 elements, 1.77 mm, f/1.95

- lens: US11698511B2/embodiment-2
- source: US11698511B2
- example: Embodiment 2, tables 4, 5, 6
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.95
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd., from the patent "Camera optical lens". It has 7
elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.77 mm at f/1.95, with a half field of 60 degrees toward the corner of the image. The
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
- Entrance pupil diameter 0.908.
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.32), (53.55, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.213 | 0.731 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | -28.712 | 0.188 | air | R2 in the patent |
| 3 | even asphere | 2.799 | 0.368 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 4 | even asphere | 2.501 | 0.569 | air | R4 in the patent |
| 5 | sphere | infinity | -0.068 | air | S1 in the patent, stop |
| 6 | even asphere | 2.642 | 0.838 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -1.894 | 0.221 | air | R6 in the patent |
| 8 | even asphere | 26.738 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.731 | 0.093 | air | R8 in the patent |
| 10 | even asphere | -9.586 | 0.569 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -36.873 | 0.132 | air | R10 in the patent |
| 12 | even asphere | 10.851 | 0.575 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.008 | 0.04 | air | R12 in the patent |
| 14 | XY polynomial | 1.126 | 0.364 | 1.6153 / 26 | R13 in the patent, element 7 |
| 15 | XY polynomial | 0.603 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.429 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -22.585 | 9.3773E-02 | -5.4947E-02 | 2.4152E-02 | -7.3003E-03 | 1.4773E-03 | -1.8858E-04 | 1.3558E-05 |
| 2 | 10 | 7.4056E-01 | -1.5621E+00 | 3.9141E+00 | -8.0695E+00 | 1.1617E+01 | -1.0870E+01 | 6.2344E+00 |
| 3 | -8.5954 | 4.9254E-01 | -1.3376E+00 | 4.6014E+00 | -1.2655E+01 | 2.4756E+01 | -3.2061E+01 | 2.5832E+01 |
| 4 | -2.4392 | 2.4366E-01 | -4.1277E-01 | 2.2549E+00 | -7.1234E+00 | 1.7208E+01 | -3.0843E+01 | 3.8790E+01 |
| 6 | -6.4651 | 6.8199E-02 | 4.0594E-02 | -4.1514E-01 | 1.1048E+00 | -1.6057E+00 | 7.6134E-01 | 0 |
| 7 | 2.064 | -9.4376E-02 | 1.5041E-01 | 1.7828E-01 | -2.1654E+00 | 7.3661E+00 | -1.4849E+01 | 1.8142E+01 |
| 8 | -10 | -4.5023E-01 | 4.9829E-01 | -7.2043E-01 | 5.3438E-01 | -1.7454E-01 | 5.8276E-01 | -2.4004E+00 |
| 9 | -9.1499 | -2.8230E-01 | 1.8456E-01 | 6.2771E-01 | -2.2601E+00 | 3.4250E+00 | -2.8907E+00 | 1.3896E+00 |
| 10 | -8.8754 | 2.2798E-02 | -4.8706E-01 | 2.1360E+00 | -4.5396E+00 | 5.4120E+00 | -3.6855E+00 | 1.3478E+00 |
| 11 | -8.1202 | 8.4745E-02 | -1.0372E+00 | 2.2450E+00 | -3.1537E+00 | 2.9309E+00 | -1.7284E+00 | 5.8877E-01 |
| 12 | -10 | 3.8868E-01 | -1.2534E+00 | 2.1477E+00 | -2.4357E+00 | 1.8565E+00 | -9.3402E-01 | 2.8708E-01 |
| 13 | -0.73436 | 5.2836E-01 | -7.9584E-01 | 1.0863E+00 | -8.8022E-01 | 4.4871E-01 | -1.6483E-01 | 4.6483E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.1282E-07 | 0 |
| 2 | -1.9582E+00 | 2.5268E-01 |
| 3 | -1.1590E+01 | 2.1839E+00 |
| 4 | -2.8681E+01 | 8.9050E+00 |
| 6 | 0 | 0 |
| 7 | -1.2203E+01 | 3.3938E+00 |
| 8 | 2.9532E+00 | -1.1342E+00 |
| 9 | -3.4812E-01 | 3.4165E-02 |
| 10 | -2.0646E-01 | 0 |
| 11 | -8.9826E-02 | 1.4131E-03 |
| 12 | -4.6728E-02 | 2.9150E-03 |
| 13 | -8.7543E-03 | 7.5912E-04 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | -2.1309 | -2.9605 |
| x^4 y^0 | -3.8036E-01 | -2.7548E-01 |
| x^2 y^2 | -7.6102E-01 | -5.5146E-01 |
| x^0 y^4 | -3.8089E-01 | -2.7628E-01 |
| x^6 y^0 | -9.0139E-03 | 2.3688E-01 |
| x^4 y^2 | -2.7472E-02 | 7.1105E-01 |
| x^2 y^4 | -2.6856E-02 | 7.1042E-01 |
| x^0 y^6 | -7.6432E-03 | 2.3857E-01 |
| x^8 y^0 | 4.7466E-01 | -1.3324E-01 |
| x^6 y^2 | 1.8998E+00 | -5.3316E-01 |
| x^4 y^4 | 2.8493E+00 | -7.9886E-01 |
| x^2 y^6 | 1.8982E+00 | -5.3291E-01 |
| x^0 y^8 | 4.7381E-01 | -1.3439E-01 |
| x^10 y^0 | -5.7752E-01 | 4.9813E-02 |
| x^8 y^2 | -2.8884E+00 | 2.4912E-01 |
| x^6 y^4 | -5.7753E+00 | 4.9852E-01 |
| x^4 y^6 | -5.7753E+00 | 4.9758E-01 |
| x^2 y^8 | -2.8882E+00 | 2.4920E-01 |
| x^0 y^10 | -5.7764E-01 | 4.9931E-02 |
| x^12 y^0 | 3.6887E-01 | -1.2251E-02 |
| x^10 y^2 | 2.2134E+00 | -7.3529E-02 |
| x^8 y^4 | 5.5327E+00 | -1.8389E-01 |
| x^6 y^6 | 7.3774E+00 | -2.4504E-01 |
| x^4 y^8 | 5.5321E+00 | -1.8385E-01 |
| x^2 y^10 | 2.2145E+00 | -7.3443E-02 |
| x^0 y^12 | 3.6894E-01 | -1.2116E-02 |
| x^14 y^0 | -1.4281E-01 | 1.8930E-03 |
| x^12 y^2 | -9.9971E-01 | 1.3254E-02 |
| x^10 y^4 | -2.9993E+00 | 3.9727E-02 |
| x^8 y^6 | -4.9987E+00 | 6.6221E-02 |
| x^6 y^8 | -4.9989E+00 | 6.6222E-02 |
| x^4 y^10 | -2.9989E+00 | 3.9812E-02 |
| x^2 y^12 | -9.9970E-01 | 1.3259E-02 |
| x^0 y^14 | -1.4272E-01 | 1.8571E-03 |
| x^16 y^0 | 3.3493E-02 | -1.6685E-04 |
| x^14 y^2 | 2.6794E-01 | -1.3329E-03 |
| x^12 y^4 | 9.3789E-01 | -4.6650E-03 |
| x^10 y^6 | 1.8757E+00 | -9.3176E-03 |
| x^8 y^8 | 2.3444E+00 | -1.1673E-02 |
| x^6 y^10 | 1.8760E+00 | -9.3251E-03 |
| x^4 y^12 | 9.3783E-01 | -4.6559E-03 |
| x^2 y^14 | 2.6772E-01 | -1.3541E-03 |
| x^0 y^16 | 3.3505E-02 | -1.6521E-04 |
| x^18 y^0 | -4.3728E-03 | 6.5618E-06 |
| x^16 y^2 | -3.9353E-02 | 5.8804E-05 |
| x^14 y^4 | -1.5740E-01 | 2.3654E-04 |
| x^12 y^6 | -3.6725E-01 | 5.5672E-04 |
| x^10 y^8 | -5.5073E-01 | 8.3179E-04 |
| x^8 y^10 | -5.5078E-01 | 8.2433E-04 |
| x^6 y^12 | -3.6736E-01 | 5.5563E-04 |
| x^4 y^14 | -1.5743E-01 | 2.3202E-04 |
| x^2 y^16 | -3.9518E-02 | 4.7063E-05 |
| x^0 y^18 | -4.4078E-03 | 5.8245E-06 |
| x^20 y^0 | 2.4366E-04 | -2.4318E-08 |
| x^18 y^2 | 2.4360E-03 | -2.5588E-07 |
| x^16 y^4 | 1.0955E-02 | -1.1990E-06 |
| x^14 y^6 | 2.9213E-02 | -4.4710E-06 |
| x^12 y^8 | 5.1107E-02 | -7.0147E-06 |
| x^10 y^10 | 6.1306E-02 | -7.1754E-06 |
| x^8 y^12 | 5.1124E-02 | -6.2187E-06 |
| x^6 y^14 | 2.9213E-02 | -3.7190E-06 |
| x^4 y^16 | 1.0981E-02 | -2.0221E-06 |
| x^2 y^18 | 2.5221E-03 | 4.8888E-06 |
| x^0 y^20 | 2.4976E-04 | 1.0547E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -4.434 | mm | 0.0355 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -68.932 | mm | 0.551 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.161 | mm | 0.0173 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -6.343 | mm | 0.0507 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -23.894 | mm | 0.191 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.718 | mm | 0.0137 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.856 | mm | 0.0228 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.32) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.55, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.099 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.099.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The patent's text labels some columns of the XY table with wrong powers (x^10 y^0 where x^10 y^6
  belongs). The columns follow the regular order of the powers, so the terms were taken in that
  order.
- The stop lies 0.068 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element4` (calculated -6.404): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
