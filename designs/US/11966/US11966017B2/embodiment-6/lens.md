# Wide-angle lens with freeform surfaces, 7 elements, 1.8 mm, f/1.95

- lens: US11966017B2/embodiment-6
- source: US11966017B2
- example: Embodiment 6, tables 16, 17, 18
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
7 elements with 2 freeform surfaces (XY polynomials up to order 18) and 12 even aspheres. The focal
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 44.775), (53.655, 0), (54.1825, 46.1021).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2.726 | 0.749 | 1.5444 / 56.43 | R1 in the patent, element 1 |
| 2 | XY polynomial | 4.554 | 0.668 | air | R2 in the patent |
| 3 | even asphere | 1.978 | 0.325 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 4 | even asphere | 3.615 | 0.203 | air | R4 in the patent |
| 5 | sphere | infinity | -0.037 | air | S1 in the patent, stop |
| 6 | even asphere | 3.103 | 0.811 | 1.5444 / 56.43 | R5 in the patent, element 3 |
| 7 | even asphere | -2.305 | 0.085 | air | R6 in the patent |
| 8 | even asphere | -6.655 | 0.24 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | 8.104 | 0.066 | air | R8 in the patent |
| 10 | even asphere | 7.166 | 0.597 | 1.5444 / 56.43 | R9 in the patent, element 5 |
| 11 | even asphere | -8.86 | 0.309 | air | R10 in the patent |
| 12 | even asphere | -4.676 | 0.474 | 1.5444 / 56.43 | R11 in the patent, element 6 |
| 13 | even asphere | -1.492 | 0.04 | air | R12 in the patent |
| 14 | even asphere | 1 | 0.413 | 1.6032 / 28.29 | R13 in the patent, element 7 |
| 15 | even asphere | 0.69 | 0.6 | air | R14 in the patent |
| 16 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R15 in the patent |
| 17 | sphere | infinity | 0.346 | air | R16 in the patent, to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -5.2169 | 2.0382E-01 | -2.0766E-01 | 7.9087E-01 | -2.6257E+00 | 4.0678E+00 | -1.4696E+00 | -4.8901E+00 |
| 4 | 5.9007 | 1.8044E-01 | 5.5490E-02 | -7.8413E-01 | 2.6983E+00 | -5.2333E+00 | 4.0688E+00 | 0 |
| 6 | 2.0264 | 1.1803E-01 | -2.7998E-02 | -1.4908E-01 | 6.1913E-01 | -2.0315E+00 | 4.9615E+00 | -7.3853E+00 |
| 7 | 2.5303 | -8.6322E-02 | -6.0591E-01 | 4.0101E+00 | -1.8572E+01 | 5.5000E+01 | -9.8736E+01 | 1.0458E+02 |
| 8 | 10 | -9.1545E-02 | -7.2999E-01 | 3.4380E+00 | -1.4554E+01 | 3.5386E+01 | -4.6743E+01 | 3.1804E+01 |
| 9 | 10 | -7.7165E-02 | -1.4001E-01 | 1.8582E+00 | -6.8510E+00 | 1.3101E+01 | -1.4363E+01 | 9.1334E+00 |
| 10 | -8.6592 | -2.2015E-01 | -2.9643E-03 | 1.3608E+00 | -3.1901E+00 | 3.0778E+00 | -6.5908E-01 | -1.0926E+00 |
| 11 | -10 | -2.9215E-02 | -2.2472E-01 | -3.4580E-01 | 1.9659E+00 | -3.7521E+00 | 4.1338E+00 | -2.7364E+00 |
| 12 | 6.5366 | 5.8174E-01 | -1.0336E+00 | 1.5359E+00 | -2.0221E+00 | 1.9668E+00 | -1.3584E+00 | 6.3168E-01 |
| 13 | -0.32501 | 3.7557E-01 | -3.3256E-01 | 7.4698E-01 | -1.3471E+00 | 1.3074E+00 | -7.3551E-01 | 2.4234E-01 |
| 14 | -2.7476 | -2.4563E-01 | -5.3954E-02 | 2.9269E-01 | -3.7101E-01 | 2.4868E-01 | -9.4786E-02 | 2.0615E-02 |
| 15 | -2.4126 | -2.6828E-01 | 2.0937E-01 | -1.2958E-01 | 5.7188E-02 | -1.7099E-02 | 3.3512E-03 | -4.1077E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 6.9361E+00 | -2.7494E+00 |
| 4 | 0 | 0 |
| 6 | 5.8135E+00 | -1.8472E+00 |
| 7 | -6.0327E+01 | 1.4668E+01 |
| 8 | -9.3812E+00 | 6.1576E-01 |
| 9 | -3.1446E+00 | 4.5377E-01 |
| 10 | 8.6392E-01 | -1.9505E-01 |
| 11 | 1.0040E+00 | -1.5538E-01 |
| 12 | -1.7755E-01 | 2.2584E-02 |
| 13 | -4.3418E-02 | 3.2810E-03 |
| 14 | -2.3834E-03 | 1.1363E-04 |
| 15 | 2.8455E-05 | -8.4696E-07 |

| term | surface 1 | surface 2 |
|---|---|---|
| K | -25 | -8.7787 |
| x^4 y^0 | 8.9975E-02 | 3.5842E-01 |
| x^2 y^2 | 1.8008E-01 | 7.1806E-01 |
| x^0 y^4 | 9.0038E-02 | 3.5773E-01 |
| x^6 y^0 | -4.6928E-02 | -2.5371E-01 |
| x^4 y^2 | -1.4098E-01 | -7.6155E-01 |
| x^2 y^4 | -1.4083E-01 | -7.6023E-01 |
| x^0 y^6 | -4.6988E-02 | -2.5052E-01 |
| x^8 y^0 | 2.0531E-02 | 3.4578E-01 |
| x^6 y^2 | 8.2242E-02 | 1.3685E+00 |
| x^4 y^4 | 1.2328E-01 | 2.0605E+00 |
| x^2 y^6 | 8.2109E-02 | 1.3789E+00 |
| x^0 y^8 | 2.0593E-02 | 3.4417E-01 |
| x^10 y^0 | -6.5998E-03 | -4.0270E-01 |
| x^8 y^2 | -3.3020E-02 | -1.9847E+00 |
| x^6 y^4 | -6.5989E-02 | -4.0312E+00 |
| x^4 y^6 | -6.6035E-02 | -3.9652E+00 |
| x^2 y^8 | -3.2985E-02 | -2.0394E+00 |
| x^0 y^10 | -6.6152E-03 | -4.0480E-01 |
| x^12 y^0 | 1.4560E-03 | 5.0368E-01 |
| x^10 y^2 | 8.7353E-03 | 3.0166E+00 |
| x^8 y^4 | 2.1827E-02 | 7.6350E+00 |
| x^6 y^6 | 2.9112E-02 | 1.0107E+01 |
| x^4 y^8 | 2.1854E-02 | 7.4569E+00 |
| x^2 y^10 | 8.7257E-03 | 3.0956E+00 |
| x^0 y^12 | 1.4525E-03 | 4.9994E-01 |
| x^14 y^0 | -2.0529E-04 | -5.1612E-01 |
| x^12 y^2 | -1.4362E-03 | -3.6378E+00 |
| x^10 y^4 | -4.3112E-03 | -1.0878E+01 |
| x^8 y^6 | -7.1876E-03 | -1.8147E+01 |
| x^6 y^8 | -7.1826E-03 | -1.8091E+01 |
| x^4 y^10 | -4.3110E-03 | -1.0824E+01 |
| x^2 y^12 | -1.4399E-03 | -3.6304E+00 |
| x^0 y^14 | -2.0502E-04 | -5.1172E-01 |
| x^16 y^0 | 1.6598E-05 | 3.1062E-01 |
| x^14 y^2 | 1.3258E-04 | 2.5015E+00 |
| x^12 y^4 | 4.6607E-04 | 8.7146E+00 |
| x^10 y^6 | 9.3115E-04 | 1.7132E+01 |
| x^8 y^8 | 1.1633E-03 | 2.1724E+01 |
| x^6 y^10 | 9.2885E-04 | 1.7731E+01 |
| x^4 y^12 | 4.6577E-04 | 8.6271E+00 |
| x^2 y^14 | 1.3614E-04 | 2.4110E+00 |
| x^0 y^16 | 1.7249E-05 | 3.1805E-01 |
| x^18 y^0 | -5.8534E-07 | -7.6791E-02 |
| x^16 y^2 | -5.2446E-06 | -6.9193E-01 |
| x^14 y^4 | -2.1369E-05 | -2.8000E+00 |
| x^12 y^6 | -4.9015E-05 | -6.2503E+00 |
| x^10 y^8 | -7.4736E-05 | -9.4797E+00 |
| x^8 y^10 | -7.3719E-05 | -9.9268E+00 |
| x^6 y^12 | -4.8998E-05 | -6.6090E+00 |
| x^4 y^14 | -2.1752E-05 | -2.6822E+00 |
| x^2 y^16 | -5.7459E-06 | -6.4183E-01 |
| x^0 y^18 | -6.9555E-07 | -8.3223E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.01 | mm | 0.0241 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | 6.07 | mm | 0.0486 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.557 | mm | 0.0205 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -5.29 | mm | 0.0423 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | 7.351 | mm | 0.0588 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 3.813 | mm | 0.0305 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | -7.392 | mm | 0.0591 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 44.775) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (53.655, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (54.1825, 46.1021) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 6.099 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 6.099.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.037 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated 6.124), `f_element4` (calculated -5.339): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
