# Miniature camera lens with freeform surfaces, 5 elements, 5.757 mm, f/2.4

- lens: US11803031B2/embodiment-1
- source: US11803031B2
- example: Embodiment 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.757
- f_number: 2.4
- half_field_deg: 22.905
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 5.757 mm at f/2.4, with a half field of 22.905 degrees toward the corner of the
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
- Entrance pupil diameter 2.399.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.46), (18.83, 0), (18.6761, 14.2255).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.424 | air | S1 in the patent, stop |
| 2 | even asphere | 1.802 | 0.919 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | even asphere | -11.871 | 0.347 | air | R2 in the patent |
| 4 | even asphere | -5.921 | 0.237 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 3.147 | 0.498 | air | R4 in the patent |
| 6 | even asphere | 6.638 | 0.485 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -13.515 | 0.824 | air | R6 in the patent |
| 8 | XY polynomial | 6.099 | 0.37 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | XY polynomial | 3.698 | 0.8 | air | R8 in the patent |
| 10 | even asphere | -3.6 | 0.577 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -18.071 | 0.236 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.204 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.010911 | -1.6426E-03 | 2.7887E-03 | -4.7627E-03 | 4.9390E-03 | -1.3217E-03 | -7.5372E-04 | 2.6062E-04 |
| 3 | 87.715 | 3.6422E-02 | -6.8373E-03 | 9.4042E-03 | -3.3844E-03 | -1.9701E-03 | -8.6161E-04 | 1.5711E-03 |
| 4 | 23.08 | 7.5944E-02 | 8.2889E-03 | -2.5989E-02 | -2.9377E-03 | 1.0345E-02 | 2.4745E-03 | -1.4506E-03 |
| 5 | 3.8587 | 8.0758E-03 | 7.5561E-02 | -6.3539E-02 | -4.8156E-03 | 2.2969E-02 | 7.1716E-03 | -5.0849E-03 |
| 6 | -115.78 | -3.8480E-02 | 2.7099E-02 | 7.7042E-03 | 3.7745E-03 | -5.3106E-03 | -2.0509E-03 | 2.1775E-03 |
| 7 | 77.668 | -8.1482E-02 | 5.4953E-02 | -1.4213E-02 | 3.6905E-03 | 2.7175E-03 | -2.2872E-03 | 9.8753E-04 |
| 10 | 0.64735 | -6.4285E-03 | 7.6790E-03 | -1.5498E-03 | -1.7815E-04 | 6.8615E-05 | 2.1367E-05 | -3.8150E-06 |
| 11 | -698.14 | -5.4005E-02 | 1.3293E-02 | -2.4950E-03 | 9.3033E-05 | 6.5614E-06 | -2.2364E-06 | 7.2491E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.0601E-04 | -9.0498E-05 |
| 3 | 9.3150E-04 | -6.4769E-04 |
| 4 | 4.9774E-04 | -7.3690E-04 |
| 5 | -1.6482E-03 | -9.6234E-04 |
| 6 | 1.0423E-03 | -8.7722E-04 |
| 7 | -2.7942E-04 | -9.0825E-05 |
| 10 | 5.1031E-07 | -1.5481E-07 |
| 11 | 1.5701E-09 | -5.2044E-10 |

| term | surface 8 | surface 9 |
|---|---|---|
| K | 15.016 | 2.352 |
| x^4 y^0 | -1.8121E-01 | -1.2356E-01 |
| x^2 y^2 | -3.6596E-01 | -2.5110E-01 |
| x^0 y^4 | -1.8154E-01 | -1.2325E-01 |
| x^6 y^0 | 2.0376E-02 | 2.4623E-02 |
| x^4 y^2 | 6.2333E-02 | 7.5643E-02 |
| x^2 y^4 | 6.4598E-02 | 7.8358E-02 |
| x^0 y^6 | 2.0794E-02 | 2.4327E-02 |
| x^8 y^0 | 6.2869E-03 | 2.4205E-03 |
| x^6 y^2 | 2.4303E-02 | 8.2088E-03 |
| x^4 y^4 | 3.7482E-02 | 1.1048E-02 |
| x^2 y^6 | 2.6135E-02 | 8.6087E-03 |
| x^0 y^8 | 6.6645E-03 | 1.9758E-03 |
| x^10 y^0 | -5.5734E-03 | -8.6909E-04 |
| x^8 y^2 | -2.7773E-02 | -3.4700E-03 |
| x^6 y^4 | -6.0947E-02 | -6.7356E-03 |
| x^4 y^6 | -5.3968E-02 | -7.6941E-03 |
| x^2 y^8 | -2.8059E-02 | -3.2633E-03 |
| x^0 y^10 | -6.8206E-03 | -5.3456E-04 |
| x^12 y^0 | 3.8758E-03 | -6.7421E-04 |
| x^10 y^2 | 2.3290E-02 | -3.8345E-03 |
| x^8 y^4 | 5.6952E-02 | -9.5391E-03 |
| x^6 y^6 | 7.5747E-02 | -1.2585E-02 |
| x^4 y^8 | 5.7689E-02 | -9.7294E-03 |
| x^2 y^10 | 2.3444E-02 | -3.7903E-03 |
| x^0 y^12 | 3.7342E-03 | -4.7625E-04 |
| x^14 y^0 | -1.9075E-03 | 2.8386E-04 |
| x^12 y^2 | -1.3543E-02 | 1.6219E-03 |
| x^10 y^4 | -3.8391E-02 | 4.8112E-03 |
| x^8 y^6 | -6.5625E-02 | 8.1922E-03 |
| x^6 y^8 | -6.7329E-02 | 8.1704E-03 |
| x^4 y^10 | -4.2636E-02 | 4.7897E-03 |
| x^2 y^12 | -1.3048E-02 | 1.6617E-03 |
| x^0 y^14 | -8.6638E-04 | 1.4014E-04 |
| x^16 y^0 | 2.2990E-04 | -6.0091E-05 |
| x^14 y^2 | 1.5418E-03 | -4.4712E-04 |
| x^12 y^4 | 8.4423E-03 | -1.5795E-03 |
| x^10 y^6 | 1.7079E-02 | -3.1314E-03 |
| x^8 y^8 | 1.8861E-02 | -3.8677E-03 |
| x^6 y^10 | 1.2474E-02 | -3.1547E-03 |
| x^4 y^12 | 5.1821E-03 | -1.5563E-03 |
| x^2 y^14 | 3.2760E-03 | -4.4977E-04 |
| x^0 y^16 | -4.9777E-05 | -4.3208E-05 |
| x^18 y^0 | -8.2211E-05 | 2.1578E-05 |
| x^16 y^2 | -8.2219E-04 | 1.9302E-04 |
| x^14 y^4 | -2.2115E-03 | 7.9662E-04 |
| x^12 y^6 | -5.1238E-03 | 1.8404E-03 |
| x^10 y^8 | -6.7885E-03 | 2.7224E-03 |
| x^8 y^10 | -6.8112E-04 | 2.7689E-03 |
| x^6 y^12 | -5.3661E-03 | 1.8389E-03 |
| x^4 y^14 | -1.1416E-02 | 7.5505E-04 |
| x^2 y^16 | 4.5295E-03 | 1.1247E-04 |
| x^0 y^18 | -2.3375E-04 | 2.9794E-05 |
| x^20 y^0 | -4.6904E-06 | -4.6829E-06 |
| x^18 y^2 | 1.9721E-05 | -4.3274E-05 |
| x^16 y^4 | -8.0698E-04 | -1.5981E-04 |
| x^14 y^6 | -5.1469E-03 | -4.4987E-04 |
| x^12 y^8 | -6.2091E-03 | -8.9918E-04 |
| x^10 y^10 | -1.6921E-02 | -1.0382E-03 |
| x^8 y^12 | -1.1844E-03 | -7.5409E-04 |
| x^6 y^14 | 2.6763E-03 | -3.8449E-04 |
| x^4 y^16 | 4.6162E-03 | -1.3139E-04 |
| x^2 y^18 | -5.1497E-03 | -8.6000E-05 |
| x^0 y^20 | 7.3456E-05 | -8.0801E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.757 | mm | 0.023 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.931 | mm | 0.0234 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -3.041 | mm | 0.0243 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.724 | mm | 0.0538 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -18.167 | mm | 0.145 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.34 | mm | 0.0667 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 14.46) deg | 1.5 | mm | 0.03 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (18.83, 0) deg | 2 | mm | 0.04 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (18.6761, 14.2255) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.707 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.707.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.424 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -3.077), `f_element3` (calculated 6.8): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source. What it found is corrected here: the missing
  focal length of element 1.
