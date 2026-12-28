# Wide-angle lens with freeform surfaces, 7 elements, 1.77 mm, f/1.95

- lens: US11662554B2/embodiment-1
- source: US11662554B2
- example: Embodiment 1, tables 1, 2, 3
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.29), (53.69, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.071 | 0.712 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | -4.499 | 0.139 | air | R2 in the patent |
| 3 | even asphere | 4.579 | 0.433 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 4 | even asphere | 2.705 | 0.564 | air | R4 in the patent |
| 5 | sphere | infinity | -0.048 | air | S1 in the patent, stop |
| 6 | even asphere | 2.758 | 0.797 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -2.075 | 0.231 | air | R6 in the patent |
| 8 | even asphere | 16.567 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.418 | 0.087 | air | R8 in the patent |
| 10 | even asphere | -17.075 | 0.594 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -20.654 | 0.112 | air | R10 in the patent |
| 12 | XY polynomial | -299.953 | 0.569 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | XY polynomial | -0.932 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.136 | 0.375 | 1.6153 / 26 | R13 in the patent, element 7 |
| 15 | even asphere | 0.605 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.444 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -18.339 | 9.5091E-02 | -5.7882E-02 | 2.5208E-02 | -7.4051E-03 | 1.4476E-03 | -1.7891E-04 | 1.2545E-05 |
| 2 | 0.26255 | 8.9631E-01 | -1.9363E+00 | 4.4128E+00 | -8.1217E+00 | 1.0447E+01 | -8.7993E+00 | 4.5953E+00 |
| 3 | 9.993 | 6.0024E-01 | -1.8856E+00 | 6.0340E+00 | -1.4769E+01 | 2.5073E+01 | -2.7941E+01 | 1.9364E+01 |
| 4 | -1.462 | 2.1430E-01 | -1.3374E-01 | 3.5196E-01 | 1.0877E+00 | -5.7704E+00 | 1.1047E+01 | -9.3633E+00 |
| 6 | -5.4802 | 6.3985E-02 | -3.2584E-03 | -5.8965E-02 | 0 | 0 | 0 | 0 |
| 7 | 2.7697 | -9.0993E-02 | 1.8720E-01 | -2.5171E-01 | 1.6500E-01 | -4.4213E-02 | 0 | 0 |
| 8 | 10 | -4.5683E-01 | 6.2283E-01 | -1.5486E+00 | 4.1735E+00 | -9.6470E+00 | 1.5679E+01 | -1.6572E+01 |
| 9 | -9.9955 | -2.8523E-01 | 1.7508E-01 | 5.5108E-01 | -1.7117E+00 | 2.2179E+00 | -1.5460E+00 | 5.6919E-01 |
| 10 | 10 | 2.8129E-02 | -4.9701E-01 | 1.8527E+00 | -3.3257E+00 | 3.1967E+00 | -1.5127E+00 | 1.5720E-01 |
| 11 | -4.6489 | 8.0738E-02 | -7.3952E-01 | 1.4500E+00 | -2.1646E+00 | 2.2893E+00 | -1.5772E+00 | 6.5722E-01 |
| 14 | -1.9726 | -3.8614E-01 | 2.8044E-01 | -1.4958E-01 | 5.1453E-02 | -6.2106E-03 | -2.6622E-03 | 1.1972E-03 |
| 15 | -3.2191 | -1.6994E-01 | 1.1434E-01 | -5.9479E-02 | 2.1946E-02 | -5.4045E-03 | 8.2152E-04 | -6.7804E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -3.7738E-07 | 0 |
| 2 | -1.3389E+00 | 1.6482E-01 |
| 3 | -7.5085E+00 | 1.2323E+00 |
| 4 | 2.8691E+00 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 1.0071E+01 | -2.6024E+00 |
| 9 | -8.6946E-02 | 0 |
| 10 | 1.3470E-01 | -3.9295E-02 |
| 11 | -1.4506E-01 | 1.2405E-02 |
| 14 | -1.7914E-04 | 9.4688E-06 |
| 15 | 2.0477E-06 | 3.2406E-08 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | 10 | -0.75439 |
| x^4 y^0 | 3.2484E-01 | 4.9995E-01 |
| x^2 y^2 | 6.4831E-01 | 9.9866E-01 |
| x^0 y^4 | 3.2374E-01 | 4.9895E-01 |
| x^6 y^0 | -9.2282E-01 | -7.4701E-01 |
| x^4 y^2 | -2.7666E+00 | -2.2398E+00 |
| x^2 y^4 | -2.7654E+00 | -2.2395E+00 |
| x^0 y^6 | -9.2136E-01 | -7.4614E-01 |
| x^8 y^0 | 1.6504E+00 | 1.3198E+00 |
| x^6 y^2 | 6.5975E+00 | 5.2776E+00 |
| x^4 y^4 | 9.8993E+00 | 7.9167E+00 |
| x^2 y^6 | 6.5961E+00 | 5.2778E+00 |
| x^0 y^8 | 1.6492E+00 | 1.3193E+00 |
| x^10 y^0 | -2.0731E+00 | -1.4530E+00 |
| x^8 y^2 | -1.0361E+01 | -7.2641E+00 |
| x^6 y^4 | -2.0734E+01 | -1.4532E+01 |
| x^4 y^6 | -2.0725E+01 | -1.4527E+01 |
| x^2 y^8 | -1.0364E+01 | -7.2656E+00 |
| x^0 y^10 | -2.0733E+00 | -1.4532E+00 |
| x^12 y^0 | 1.7603E+00 | 1.0095E+00 |
| x^10 y^2 | 1.0562E+01 | 6.0579E+00 |
| x^8 y^4 | 2.6407E+01 | 1.5144E+01 |
| x^6 y^6 | 3.5210E+01 | 2.0192E+01 |
| x^4 y^8 | 2.6409E+01 | 1.5146E+01 |
| x^2 y^10 | 1.0563E+01 | 6.0571E+00 |
| x^0 y^12 | 1.7608E+00 | 1.0098E+00 |
| x^14 y^0 | -9.8642E-01 | -4.5827E-01 |
| x^12 y^2 | -6.9061E+00 | -3.2082E+00 |
| x^10 y^4 | -2.0716E+01 | -9.6237E+00 |
| x^8 y^6 | -3.4528E+01 | -1.6039E+01 |
| x^6 y^8 | -3.4524E+01 | -1.6040E+01 |
| x^4 y^10 | -2.0717E+01 | -9.6249E+00 |
| x^2 y^12 | -6.9058E+00 | -3.2078E+00 |
| x^0 y^14 | -9.8634E-01 | -4.5815E-01 |
| x^16 y^0 | 3.4402E-01 | 1.3249E-01 |
| x^14 y^2 | 2.7517E+00 | 1.0596E+00 |
| x^12 y^4 | 9.6319E+00 | 3.7090E+00 |
| x^10 y^6 | 1.9263E+01 | 7.4182E+00 |
| x^8 y^8 | 2.4078E+01 | 9.2721E+00 |
| x^6 y^10 | 1.9261E+01 | 7.4178E+00 |
| x^4 y^12 | 9.6282E+00 | 3.7079E+00 |
| x^2 y^14 | 2.7520E+00 | 1.0602E+00 |
| x^0 y^16 | 3.4401E-01 | 1.3234E-01 |
| x^18 y^0 | -6.6671E-02 | -2.1971E-02 |
| x^16 y^2 | -5.9998E-01 | -1.9779E-01 |
| x^14 y^4 | -2.4002E+00 | -7.9110E-01 |
| x^12 y^6 | -5.5997E+00 | -1.8461E+00 |
| x^10 y^8 | -8.3998E+00 | -2.7696E+00 |
| x^8 y^10 | -8.4018E+00 | -2.7691E+00 |
| x^6 y^12 | -5.6032E+00 | -1.8455E+00 |
| x^4 y^14 | -2.3990E+00 | -7.9161E-01 |
| x^2 y^16 | -5.9957E-01 | -1.9758E-01 |
| x^0 y^18 | -6.6855E-02 | -2.1981E-02 |
| x^20 y^0 | 5.4366E-03 | 1.5760E-03 |
| x^18 y^2 | 5.4536E-02 | 1.5832E-02 |
| x^16 y^4 | 2.4489E-01 | 7.1110E-02 |
| x^14 y^6 | 6.5366E-01 | 1.8962E-01 |
| x^12 y^8 | 1.1424E+00 | 3.3229E-01 |
| x^10 y^10 | 1.3727E+00 | 3.9832E-01 |
| x^8 y^12 | 1.1448E+00 | 3.3201E-01 |
| x^6 y^14 | 6.5604E-01 | 1.8990E-01 |
| x^4 y^16 | 2.4450E-01 | 7.1342E-02 |
| x^2 y^18 | 5.4372E-02 | 1.5657E-02 |
| x^0 y^20 | 5.4926E-03 | 1.5897E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -7.837 | mm | 0.0627 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -10.626 | mm | 0.085 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.302 | mm | 0.0184 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -6.318 | mm | 0.0505 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -191.666 | mm | 1.53 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.711 | mm | 0.0137 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.863 | mm | 0.0229 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.29) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.69, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.099 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.099.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.048 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -10.72), `f_element4` (calculated -6.38): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
