# Miniature camera lens with freeform surfaces, 5 elements, 3.73 mm, f/2.2

- lens: US11747591B2/embodiment-4
- source: US11747591B2
- example: Embodiment 4, tables 10, 11, 12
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 25.35), (32.475, 0), (32.7032, 25.7132).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.245 | air | S1 in the patent, stop |
| 2 | XY polynomial | 1.529 | 0.65 | 1.544 / 56.4 | R1 in the patent, element 1 |
| 3 | XY polynomial | 4.786 | 0.5 | air | R2 in the patent |
| 4 | even asphere | -4.61 | 0.249 | 1.68 / 18.4 | R3 in the patent, element 2 |
| 5 | even asphere | -9.709 | 0.102 | air | R4 in the patent |
| 6 | even asphere | 5.833 | 0.694 | 1.544 / 56.4 | R5 in the patent, element 3 |
| 7 | even asphere | 22.823 | 0.248 | air | R6 in the patent |
| 8 | even asphere | -153.933 | 0.617 | 1.68 / 18.4 | R7 in the patent, element 4 |
| 9 | even asphere | -10.282 | 0.06 | air | R8 in the patent |
| 10 | even asphere | 2.653 | 0.721 | 1.68 / 18.4 | R9 in the patent, element 5 |
| 11 | even asphere | 1.422 | 0.3 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.404 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 20.049 | -6.7862E-02 | -1.3474E-01 | 3.9914E-01 | -8.6214E-01 | 1.1152E+00 | -4.9657E-01 | 0 |
| 5 | -10 | -6.1707E-02 | -1.9034E-01 | 4.4613E-01 | -5.8417E-01 | 5.0877E-01 | -1.5015E-01 | 0 |
| 6 | 6.8039 | -1.8979E-02 | -1.1279E-01 | 1.7244E-01 | -1.6635E-01 | 8.8700E-02 | -1.7851E-02 | 0 |
| 7 | 10 | 4.2957E-02 | -1.6986E-01 | 1.9071E-01 | -1.5553E-01 | 7.6675E-02 | -2.2413E-02 | 3.1268E-03 |
| 8 | 10 | 1.6656E-01 | -2.5736E-01 | 1.5164E-01 | -5.3716E-02 | 1.4198E-03 | 2.4322E-03 | 0 |
| 9 | 7.9503 | 1.9454E-01 | -2.1764E-01 | 1.3570E-01 | -5.7343E-02 | 1.6076E-02 | -2.7763E-03 | 2.6413E-04 |
| 10 | -2.7452 | -1.3157E-01 | -2.7298E-02 | 6.4969E-02 | -2.9908E-02 | 5.4835E-03 | 8.3669E-05 | -1.9792E-04 |
| 11 | -5.2778 | -9.9957E-02 | 4.2760E-02 | -1.7461E-02 | 6.3161E-03 | -1.8838E-03 | 4.1663E-04 | -6.1366E-05 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -1.0552E-05 | 0 |
| 10 | 2.9828E-05 | -1.4810E-06 |
| 11 | 5.2245E-06 | -1.9091E-07 |

| term | surface 2 | surface 3 |
|---|---|---|
| K | -0.11434 | 9.8691 |
| x^4 y^0 | 6.5583E-03 | -1.5527E-02 |
| x^2 y^2 | 1.2263E-02 | -3.0947E-02 |
| x^0 y^4 | 6.2745E-03 | -1.5596E-02 |
| x^6 y^0 | -3.9438E-03 | -5.1003E-02 |
| x^4 y^2 | -8.5743E-03 | -1.5121E-01 |
| x^2 y^4 | -7.0410E-03 | -1.5226E-01 |
| x^0 y^6 | -2.3442E-03 | -4.9572E-02 |
| x^8 y^0 | 1.3365E-02 | 1.2205E-01 |
| x^6 y^2 | 4.7705E-02 | 4.7649E-01 |
| x^4 y^4 | 7.1845E-02 | 7.0529E-01 |
| x^2 y^6 | 4.3431E-02 | 4.8089E-01 |
| x^0 y^8 | 1.0791E-02 | 1.1840E-01 |
| x^10 y^0 | -1.6888E-02 | -3.6412E-01 |
| x^8 y^2 | -7.9620E-02 | -1.8158E+00 |
| x^6 y^4 | -1.6213E-01 | -3.6012E+00 |
| x^4 y^6 | -1.5969E-01 | -3.5221E+00 |
| x^2 y^8 | -7.7301E-02 | -1.8266E+00 |
| x^0 y^10 | -1.5532E-02 | -3.6489E-01 |
| x^12 y^0 | 0 | 4.3601E-01 |
| x^10 y^2 | 0 | 2.6545E+00 |
| x^8 y^4 | 0 | 6.6910E+00 |
| x^6 y^6 | 0 | 8.6657E+00 |
| x^4 y^8 | 0 | 6.3977E+00 |
| x^2 y^10 | 0 | 2.6876E+00 |
| x^0 y^12 | 0 | 4.4636E-01 |
| x^14 y^0 | 0 | -2.1839E-01 |
| x^12 y^2 | 0 | -1.5624E+00 |
| x^10 y^4 | 0 | -4.8060E+00 |
| x^8 y^6 | 0 | -7.8345E+00 |
| x^6 y^8 | 0 | -7.6556E+00 |
| x^4 y^10 | 0 | -4.5563E+00 |
| x^2 y^12 | 0 | -1.6010E+00 |
| x^0 y^14 | 0 | -2.2632E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.843 | mm | 0.0307 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -13.007 | mm | 0.104 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 14.139 | mm | 0.113 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 15.969 | mm | 0.128 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -5.842 | mm | 0.0467 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 25.35) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (32.475, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (32.7032, 25.7132) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 4.755 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 4.755.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.245 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -13.17), `f_element4` (calculated 16.17),
  `f_element5` (calculated -5.907): the focal lengths of this patent do not belong to the d line,
  although the table gives indices without naming another line. With the indices at 0.5461 µm,
  estimated from the Abbe numbers, all of these agree.
- A second AI compared the numbers with the source. What it found is corrected here: the polynomial
  order in the description, or notes.
