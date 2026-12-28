# Miniature camera lens with freeform surfaces, 5 elements, 3.73 mm, f/2.2

- lens: US11747591B2/embodiment-3
- source: US11747591B2
- example: Embodiment 3, tables 7, 8, 9
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.2
- half_field_deg: 38.75
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 14) and 8 even aspheres. The
focal length is 3.73 mm at f/2.2, with a half field of 38.75 degrees toward the corner of the image.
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
- Stop: surface 1.
- Entrance pupil diameter 1.695.
- Fields, field angle in deg as (x, y): (0, 0), (0, 25.455), (32.65, 0), (32.7032, 25.7132).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.243 | air | S1 in the patent, stop |
| 2 | XY polynomial | 1.532 | 0.65 | 1.544 / 56.4 | R1 in the patent, element 1 |
| 3 | XY polynomial | 5.254 | 0.509 | air | R2 in the patent |
| 4 | even asphere | -4.714 | 0.221 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | -76.923 | 0.062 | air | R4 in the patent |
| 6 | even asphere | 4.016 | 0.769 | 1.544 / 56.4 | R5 in the patent, element 3 |
| 7 | even asphere | 12.761 | 0.211 | air | R6 in the patent |
| 8 | even asphere | 29.119 | 0.653 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | -10.528 | 0.06 | air | R8 in the patent |
| 10 | even asphere | 2.682 | 0.724 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 1.425 | 0.3 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.4 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 20.491 | -5.5552E-02 | -1.6372E-01 | 5.0690E-01 | -1.0605E+00 | 1.2714E+00 | -5.4952E-01 | 0 |
| 5 | -10 | -7.6996E-02 | -1.7519E-01 | 4.6439E-01 | -6.4397E-01 | 5.5232E-01 | -1.6199E-01 | 0 |
| 6 | 0.24791 | -5.5082E-02 | -6.7027E-02 | 1.4935E-01 | -1.8040E-01 | 1.0925E-01 | -2.3891E-02 | 0 |
| 7 | -10 | 4.9403E-02 | -1.8177E-01 | 2.0762E-01 | -1.5915E-01 | 7.1810E-02 | -1.8931E-02 | 2.3895E-03 |
| 8 | -14 | 1.6521E-01 | -2.5742E-01 | 1.5410E-01 | -5.5372E-02 | 2.2305E-03 | 2.2268E-03 | 0 |
| 9 | 9.9888 | 1.8968E-01 | -2.0430E-01 | 1.2159E-01 | -4.9615E-02 | 1.3562E-02 | -2.2847E-03 | 2.1106E-04 |
| 10 | -2.6697 | -1.2862E-01 | -3.0994E-02 | 6.4394E-02 | -2.7548E-02 | 4.2941E-03 | 3.4037E-04 | -2.2107E-04 |
| 11 | -5.4014 | -9.4637E-02 | 3.3835E-02 | -9.9829E-03 | 2.0930E-03 | -3.2399E-04 | 5.6231E-05 | -1.1454E-05 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -8.1360E-06 | 0 |
| 10 | 2.9953E-05 | -1.4082E-06 |
| 11 | 1.4403E-06 | -7.0236E-08 |

| term | surface 2 | surface 3 |
|---|---|---|
| K | -0.11809 | 9.9996 |
| x^4 y^0 | 5.4655E-03 | -1.5214E-02 |
| x^2 y^2 | 1.0177E-02 | -3.1094E-02 |
| x^0 y^4 | 5.1330E-03 | -1.5305E-02 |
| x^6 y^0 | -4.0246E-03 | -5.0588E-02 |
| x^4 y^2 | -1.0285E-02 | -1.4743E-01 |
| x^2 y^4 | -7.8077E-03 | -1.4900E-01 |
| x^0 y^6 | -2.4714E-03 | -4.9410E-02 |
| x^8 y^0 | 1.2789E-02 | 1.2110E-01 |
| x^6 y^2 | 4.9848E-02 | 4.7381E-01 |
| x^4 y^4 | 6.9519E-02 | 6.9925E-01 |
| x^2 y^6 | 4.3990E-02 | 4.7941E-01 |
| x^0 y^8 | 1.0689E-02 | 1.1852E-01 |
| x^10 y^0 | -1.8774E-02 | -3.6328E-01 |
| x^8 y^2 | -9.3361E-02 | -1.8125E+00 |
| x^6 y^4 | -1.8314E-01 | -3.5987E+00 |
| x^4 y^6 | -1.8088E-01 | -3.5198E+00 |
| x^2 y^8 | -9.0239E-02 | -1.8272E+00 |
| x^0 y^10 | -1.7883E-02 | -3.6400E-01 |
| x^12 y^0 | 0 | 4.3999E-01 |
| x^10 y^2 | 0 | 2.6534E+00 |
| x^8 y^4 | 0 | 6.6933E+00 |
| x^6 y^6 | 0 | 8.6108E+00 |
| x^4 y^8 | 0 | 6.4722E+00 |
| x^2 y^10 | 0 | 2.6864E+00 |
| x^0 y^12 | 0 | 4.4684E-01 |
| x^14 y^0 | 0 | -2.2271E-01 |
| x^12 y^2 | 0 | -1.5687E+00 |
| x^10 y^4 | 0 | -4.7931E+00 |
| x^8 y^6 | 0 | -7.7941E+00 |
| x^6 y^8 | 0 | -7.6324E+00 |
| x^4 y^10 | 0 | -4.6572E+00 |
| x^2 y^12 | 0 | -1.5968E+00 |
| x^0 y^14 | 0 | -2.2776E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.728 | mm | 0.0298 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -7.3 | mm | 0.0584 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 10.405 | mm | 0.0832 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 11.303 | mm | 0.0904 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.77 | mm | 0.0462 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 25.455) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (32.65, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (32.7032, 25.7132) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.769 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.769.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- **Misprints corrected**: surface 2 (R1 in the patent), x^4 y^6: 1.8088E-01 is printed, -1.8088E-01
  is used; surface 3 (R2 in the patent), x^4 y^6: 3.5198E+00 is printed, -3.5198E+00 is used. With
  the printed numbers the light does not focus; with these it does.
- The stop lies 0.243 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -7.394), `f_element4` (calculated 11.45),
  `f_element5` (calculated -5.831): the focal lengths of this patent do not belong to the d line,
  although the table gives indices without naming another line. With the indices at 0.5461 µm,
  estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description, or notes.
