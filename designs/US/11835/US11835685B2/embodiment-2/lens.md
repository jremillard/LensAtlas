# Wide-angle lens with freeform surfaces, 7 elements, 1.77 mm, f/1.95

- lens: US11835685B2/embodiment-2
- source: US11835685B2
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 45.27), (53.54, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.089 | 0.676 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | -8.403 | 0.17 | air | R2 in the patent |
| 3 | even asphere | 3.075 | 0.43 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 4 | even asphere | 2.524 | 0.567 | air | R4 in the patent |
| 5 | sphere | infinity | -0.032 | air | S1 in the patent, stop |
| 6 | even asphere | 2.762 | 0.772 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -2.086 | 0.241 | air | R6 in the patent |
| 8 | even asphere | 17.329 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 3.509 | 0.086 | air | R8 in the patent |
| 10 | even asphere | -16.676 | 0.59 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -19.849 | 0.128 | air | R10 in the patent |
| 12 | XY polynomial | -83.582 | 0.574 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | XY polynomial | -0.93 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1.133 | 0.375 | 1.6153 / 26 | R13 in the patent, element 7 |
| 15 | even asphere | 0.603 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.434 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -19.58 | 9.3697E-02 | -5.5573E-02 | 2.4447E-02 | -7.3576E-03 | 1.4799E-03 | -1.8792E-04 | 1.3488E-05 |
| 2 | 10 | 7.1861E-01 | -1.4456E+00 | 3.2569E+00 | -5.9713E+00 | 7.6770E+00 | -6.4536E+00 | 3.3465E+00 |
| 3 | 5.488 | 3.9314E-01 | -1.2172E+00 | 4.0011E+00 | -1.0209E+01 | 1.8132E+01 | -2.1103E+01 | 1.5192E+01 |
| 4 | -2.6527 | 1.8917E-01 | 1.5173E-02 | -3.2165E-01 | 3.2234E+00 | -1.0263E+01 | 1.6785E+01 | -1.3353E+01 |
| 6 | -4.8743 | 5.7391E-02 | 2.3798E-03 | -5.5266E-02 | 0 | 0 | 0 | 0 |
| 7 | 2.7635 | -8.5037E-02 | 1.5749E-01 | -1.7535E-01 | 8.5866E-02 | -1.2827E-02 | 0 | 0 |
| 8 | 10 | -4.4159E-01 | 5.4349E-01 | -1.3668E+00 | 3.7664E+00 | -8.9062E+00 | 1.4912E+01 | -1.6263E+01 |
| 9 | -9.9252 | -2.7629E-01 | 1.3136E-01 | 6.1454E-01 | -1.7070E+00 | 2.0653E+00 | -1.3463E+00 | 4.6360E-01 |
| 10 | 10 | 1.9623E-02 | -4.9824E-01 | 1.8455E+00 | -3.1510E+00 | 2.7244E+00 | -9.6996E-01 | -1.5360E-01 |
| 11 | -10 | 7.0642E-02 | -7.0919E-01 | 1.3709E+00 | -1.9968E+00 | 2.0575E+00 | -1.3727E+00 | 5.4301E-01 |
| 14 | -1.9036 | -4.0838E-01 | 3.0502E-01 | -1.6426E-01 | 5.6466E-02 | -7.5316E-03 | -2.3110E-03 | 1.1285E-03 |
| 15 | -3.2272 | -1.7752E-01 | 1.2129E-01 | -6.3444E-02 | 2.3544E-02 | -5.8904E-03 | 9.2798E-04 | -8.2852E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.1309E-07 | 0 |
| 2 | -9.5930E-01 | 1.1468E-01 |
| 3 | -6.0735E+00 | 1.0178E+00 |
| 4 | 4.0340E+00 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 1.0130E+01 | -2.6585E+00 |
| 9 | -6.6306E-02 | 0 |
| 10 | 2.2039E-01 | -4.7944E-02 |
| 11 | -1.0845E-01 | 7.3712E-03 |
| 14 | -1.7221E-04 | 9.2096E-06 |
| 15 | 3.2264E-06 | -5.0147E-09 |

| term | surface 12 | surface 13 |
|---|---|---|
| K | -10 | -0.75747 |
| x^4 y^0 | 3.2711E-01 | 4.9534E-01 |
| x^2 y^2 | 6.5270E-01 | 9.8933E-01 |
| x^0 y^4 | 3.2593E-01 | 4.9414E-01 |
| x^6 y^0 | -9.2321E-01 | -7.4769E-01 |
| x^4 y^2 | -2.7668E+00 | -2.2414E+00 |
| x^2 y^4 | -2.7656E+00 | -2.2404E+00 |
| x^0 y^6 | -9.2192E-01 | -7.4675E-01 |
| x^8 y^0 | 1.6507E+00 | 1.3204E+00 |
| x^6 y^2 | 6.5958E+00 | 5.2785E+00 |
| x^4 y^4 | 9.8999E+00 | 7.9186E+00 |
| x^2 y^6 | 6.5946E+00 | 5.2773E+00 |
| x^0 y^8 | 1.6499E+00 | 1.3200E+00 |
| x^10 y^0 | -2.0734E+00 | -1.4530E+00 |
| x^8 y^2 | -1.0361E+01 | -7.2631E+00 |
| x^6 y^4 | -2.0736E+01 | -1.4530E+01 |
| x^4 y^6 | -2.0728E+01 | -1.4526E+01 |
| x^2 y^8 | -1.0364E+01 | -7.2636E+00 |
| x^0 y^10 | -2.0738E+00 | -1.4534E+00 |
| x^12 y^0 | 1.7601E+00 | 1.0095E+00 |
| x^10 y^2 | 1.0562E+01 | 6.0578E+00 |
| x^8 y^4 | 2.6407E+01 | 1.5144E+01 |
| x^6 y^6 | 3.5209E+01 | 2.0192E+01 |
| x^4 y^8 | 2.6408E+01 | 1.5148E+01 |
| x^2 y^10 | 1.0563E+01 | 6.0565E+00 |
| x^0 y^12 | 1.7605E+00 | 1.0099E+00 |
| x^14 y^0 | -9.8643E-01 | -4.5827E-01 |
| x^12 y^2 | -6.9065E+00 | -3.2083E+00 |
| x^10 y^4 | -2.0717E+01 | -9.6241E+00 |
| x^8 y^6 | -3.4528E+01 | -1.6040E+01 |
| x^6 y^8 | -3.4524E+01 | -1.6042E+01 |
| x^4 y^10 | -2.0717E+01 | -9.6251E+00 |
| x^2 y^12 | -6.9069E+00 | -3.2079E+00 |
| x^0 y^14 | -9.8610E-01 | -4.5816E-01 |
| x^16 y^0 | 3.4404E-01 | 1.3248E-01 |
| x^14 y^2 | 2.7516E+00 | 1.0596E+00 |
| x^12 y^4 | 9.6318E+00 | 3.7087E+00 |
| x^10 y^6 | 1.9262E+01 | 7.4181E+00 |
| x^8 y^8 | 2.4077E+01 | 9.2717E+00 |
| x^6 y^10 | 1.9261E+01 | 7.4176E+00 |
| x^4 y^12 | 9.6278E+00 | 3.7073E+00 |
| x^2 y^14 | 2.7522E+00 | 1.0602E+00 |
| x^0 y^16 | 3.4391E-01 | 1.3230E-01 |
| x^18 y^0 | -6.6660E-02 | -2.1972E-02 |
| x^16 y^2 | -5.9989E-01 | -1.9781E-01 |
| x^14 y^4 | -2.4000E+00 | -7.9113E-01 |
| x^12 y^6 | -5.5994E+00 | -1.8461E+00 |
| x^10 y^8 | -8.3989E+00 | -2.7699E+00 |
| x^8 y^10 | -8.4021E+00 | -2.7688E+00 |
| x^6 y^12 | -5.6033E+00 | -1.8456E+00 |
| x^4 y^14 | -2.3987E+00 | -7.9184E-01 |
| x^2 y^16 | -5.9866E-01 | -1.9731E-01 |
| x^0 y^18 | -6.6791E-02 | -2.1962E-02 |
| x^20 y^0 | 5.4322E-03 | 1.5759E-03 |
| x^18 y^2 | 5.4534E-02 | 1.5838E-02 |
| x^16 y^4 | 2.4499E-01 | 7.1155E-02 |
| x^14 y^6 | 6.5406E-01 | 1.8969E-01 |
| x^12 y^8 | 1.1423E+00 | 3.3237E-01 |
| x^10 y^10 | 1.3737E+00 | 3.9844E-01 |
| x^8 y^12 | 1.1460E+00 | 3.3226E-01 |
| x^6 y^14 | 6.5585E-01 | 1.8981E-01 |
| x^4 y^16 | 2.4471E-01 | 7.1600E-02 |
| x^2 y^18 | 5.3867E-02 | 1.5500E-02 |
| x^0 y^20 | 5.4768E-03 | 1.5861E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -5.29 | mm | 0.0423 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -30.051 | mm | 0.24 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.31 | mm | 0.0185 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -6.45 | mm | 0.0516 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -204.445 | mm | 1.64 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 1.718 | mm | 0.0137 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -2.853 | mm | 0.0228 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 45.27) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.54, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.101 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.101.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.032 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful value** `f_element4` (calculated -6.516): the focal lengths of this patent do not
  belong to the d line, although the table gives indices without naming another line. With the
  indices at 0.555 µm, estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source and found no mistake.
