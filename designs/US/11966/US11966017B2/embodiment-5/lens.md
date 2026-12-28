# Wide-angle lens with freeform surfaces, 7 elements, 1.8 mm, f/1.95

- lens: US11966017B2/embodiment-5
- source: US11966017B2
- example: Embodiment 5, tables 13, 14, 15
- type: wide-angle lens
- elements: 7
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.95
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
7 elements with 2 freeform surfaces (XY polynomials up to order 20) and 12 even aspheres. The focal
length is 1.8 mm at f/1.95, with a half field of 60 degrees toward the corner of the image. The free
form corrects the distortion of the rectangular image, so x, y and the diagonal are different.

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
- Entrance pupil diameter 0.923.
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.715), (53.685, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -2.79 | 0.776 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | even asphere | 4.466 | 0.635 | air | R2 in the patent |
| 3 | even asphere | 1.98 | 0.3 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 3.242 | 0.218 | air | R4 in the patent |
| 5 | sphere | infinity | -0.038 | air | S1 in the patent, stop |
| 6 | even asphere | 2.937 | 0.874 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -1.599 | 0.075 | air | R6 in the patent |
| 8 | even asphere | -5.237 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 6.63 | 0.114 | air | R8 in the patent |
| 10 | even asphere | 18.003 | 0.561 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -9.993 | 0.27 | air | R10 in the patent |
| 12 | even asphere | -3.638 | 0.473 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.486 | 0.04 | air | R12 in the patent |
| 14 | XY polynomial | 0.917 | 0.395 | 1.6032 / 28.29 | R13 in the patent, element 7 |
| 15 | XY polynomial | 0.677 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.357 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -25 | 8.7697E-02 | -4.4901E-02 | 1.9327E-02 | -6.1247E-03 | 1.3382E-03 | -1.8759E-04 | 1.5164E-05 |
| 2 | -8.3555 | 3.5609E-01 | -2.6630E-01 | 4.6958E-01 | -8.2653E-01 | 1.2945E+00 | -1.4089E+00 | 9.1592E-01 |
| 3 | -5.9846 | 2.2401E-01 | -2.5014E-01 | 8.8564E-01 | -3.4052E+00 | 6.9574E+00 | -7.7213E+00 | 2.8944E+00 |
| 4 | 5.6262 | 1.8052E-01 | 1.0781E-02 | -7.1662E-01 | 2.3988E+00 | -4.8369E+00 | 4.0916E+00 | 0 |
| 6 | -1.0817 | 1.1627E-01 | 6.1206E-02 | -9.3023E-01 | 4.5533E+00 | -1.4847E+01 | 3.1337E+01 | -4.0408E+01 |
| 7 | 0.6016 | 1.2389E-01 | -1.4635E+00 | 7.9503E+00 | -3.1167E+01 | 8.1960E+01 | -1.3785E+02 | 1.4167E+02 |
| 8 | 10 | 9.4441E-02 | -1.6653E+00 | 7.1692E+00 | -2.3984E+01 | 5.1837E+01 | -6.9467E+01 | 5.5285E+01 |
| 9 | 9.9147 | 2.6000E-02 | -6.7212E-01 | 2.8539E+00 | -7.3038E+00 | 1.1595E+01 | -1.1326E+01 | 6.6372E+00 |
| 10 | -4.7177 | -1.2014E-01 | -3.3501E-01 | 1.2121E+00 | -9.2028E-01 | -1.9063E+00 | 5.0345E+00 | -4.8185E+00 |
| 11 | 10 | 2.3012E-02 | -2.8230E-01 | -5.2264E-01 | 2.4122E+00 | -4.2170E+00 | 4.3663E+00 | -2.7601E+00 |
| 12 | 3.071 | 6.5983E-01 | -1.1009E+00 | 1.5044E+00 | -1.8907E+00 | 1.7884E+00 | -1.2151E+00 | 5.6303E-01 |
| 13 | -0.27848 | 2.8557E-01 | -1.9872E-02 | 2.4163E-01 | -8.5926E-01 | 1.0070E+00 | -6.1658E-01 | 2.1366E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -5.4361E-07 | 6.8889E-10 |
| 2 | -3.0195E-01 | 3.5124E-02 |
| 3 | 1.9734E+00 | -1.5097E+00 |
| 4 | 0 | 0 |
| 6 | 2.8555E+01 | -8.4183E+00 |
| 7 | -8.0879E+01 | 1.9630E+01 |
| 8 | -2.3941E+01 | 4.4433E+00 |
| 9 | -2.1466E+00 | 2.9442E-01 |
| 10 | 2.1812E+00 | -3.9002E-01 |
| 11 | 9.8132E-01 | -1.4904E-01 |
| 12 | -1.5929E-01 | 2.0505E-02 |
| 13 | -3.9715E-02 | 3.0936E-03 |

| term | surface 14 | surface 15 |
|---|---|---|
| K | -2.3536 | -2.3515 |
| x^4 y^0 | -3.0761E-01 | -2.3485E-01 |
| x^2 y^2 | -6.1567E-01 | -4.6950E-01 |
| x^0 y^4 | -3.0804E-01 | -2.3500E-01 |
| x^6 y^0 | 1.7093E-01 | 1.5303E-01 |
| x^4 y^2 | 5.1268E-01 | 4.5823E-01 |
| x^2 y^4 | 5.1423E-01 | 4.5962E-01 |
| x^0 y^6 | 1.7208E-01 | 1.5369E-01 |
| x^8 y^0 | -1.2268E-01 | -8.5257E-02 |
| x^6 y^2 | -4.9061E-01 | -3.4051E-01 |
| x^4 y^4 | -7.3517E-01 | -5.1108E-01 |
| x^2 y^6 | -4.9230E-01 | -3.4135E-01 |
| x^0 y^8 | -1.2346E-01 | -8.5660E-02 |
| x^10 y^0 | 5.6735E-02 | 3.7233E-02 |
| x^8 y^2 | 2.8383E-01 | 1.8611E-01 |
| x^6 y^4 | 5.6696E-01 | 3.7216E-01 |
| x^4 y^6 | 5.6676E-01 | 3.7226E-01 |
| x^2 y^8 | 2.8432E-01 | 1.8623E-01 |
| x^0 y^10 | 5.6668E-02 | 3.7243E-02 |
| x^12 y^0 | -8.2451E-03 | -1.1535E-02 |
| x^10 y^2 | -4.9529E-02 | -6.9224E-02 |
| x^8 y^4 | -1.2364E-01 | -1.7302E-01 |
| x^6 y^6 | -1.6546E-01 | -2.3082E-01 |
| x^4 y^8 | -1.2324E-01 | -1.7295E-01 |
| x^2 y^10 | -4.9420E-02 | -6.9233E-02 |
| x^0 y^12 | -8.1442E-03 | -1.1488E-02 |
| x^14 y^0 | -2.5780E-03 | 2.3740E-03 |
| x^12 y^2 | -1.8048E-02 | 1.6618E-02 |
| x^10 y^4 | -5.4133E-02 | 4.9849E-02 |
| x^8 y^6 | -9.0211E-02 | 8.3100E-02 |
| x^6 y^8 | -9.0153E-02 | 8.3077E-02 |
| x^4 y^10 | -5.4003E-02 | 4.9864E-02 |
| x^2 y^12 | -1.8158E-02 | 1.6610E-02 |
| x^0 y^14 | -2.4924E-03 | 2.3767E-03 |
| x^16 y^0 | 1.1651E-03 | -3.0524E-04 |
| x^14 y^2 | 9.3280E-03 | -2.4414E-03 |
| x^12 y^4 | 3.2645E-02 | -8.5437E-03 |
| x^10 y^6 | 6.5322E-02 | -1.7081E-02 |
| x^8 y^8 | 8.1691E-02 | -2.1366E-02 |
| x^6 y^10 | 6.5194E-02 | -1.7081E-02 |
| x^4 y^12 | 3.2667E-02 | -8.5472E-03 |
| x^2 y^14 | 9.2395E-03 | -2.4413E-03 |
| x^0 y^16 | 1.1495E-03 | -3.1032E-04 |
| x^18 y^0 | -1.6404E-04 | 2.2035E-05 |
| x^16 y^2 | -1.4760E-03 | 1.9852E-04 |
| x^14 y^4 | -5.9102E-03 | 7.9332E-04 |
| x^12 y^6 | -1.3764E-02 | 1.8520E-03 |
| x^10 y^8 | -2.0645E-02 | 2.7780E-03 |
| x^8 y^10 | -2.0636E-02 | 2.7762E-03 |
| x^6 y^12 | -1.3849E-02 | 1.8526E-03 |
| x^4 y^14 | -5.9330E-03 | 7.9155E-04 |
| x^2 y^16 | -1.4505E-03 | 1.9801E-04 |
| x^0 y^18 | -1.8509E-04 | 2.2256E-05 |
| x^20 y^0 | 8.1524E-06 | -6.7795E-07 |
| x^18 y^2 | 8.1193E-05 | -6.8167E-06 |
| x^16 y^4 | 3.6401E-04 | -3.0602E-05 |
| x^14 y^6 | 9.7789E-04 | -8.1792E-05 |
| x^12 y^8 | 1.6845E-03 | -1.4307E-04 |
| x^10 y^10 | 2.0181E-03 | -1.7140E-04 |
| x^8 y^12 | 1.7333E-03 | -1.4285E-04 |
| x^6 y^14 | 9.9927E-04 | -8.1171E-05 |
| x^4 y^16 | 3.3437E-04 | -3.1642E-05 |
| x^2 y^18 | 1.0269E-04 | -5.9166E-06 |
| x^0 y^20 | 1.2458E-05 | -6.1864E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.03 | mm | 0.0242 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 6.96 | mm | 0.0557 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.034 | mm | 0.0163 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -4.23 | mm | 0.0338 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 11.85 | mm | 0.0948 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 4.267 | mm | 0.0341 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -11.293 | mm | 0.0903 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.715) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.685, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.1 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.1.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.038 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 7.03), `f_element4` (calculated -4.268): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
