# Miniature camera lens with freeform surfaces, 5 elements, 8.85 mm, f/2.23

- lens: US11803031B2/embodiment-4
- source: US11803031B2
- example: Embodiment 4, tables 10, 11, 12
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.85
- f_number: 2.23
- half_field_deg: 13.715
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 18) and 8 even aspheres. The
focal length is 8.85 mm at f/2.23, with a half field of 13.715 degrees toward the corner of the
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
- Entrance pupil diameter 3.969.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.425), (11.105, 0), (11.0475, 8.3307).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.907 | air | S1 in the patent, stop |
| 2 | even asphere | 2.419 | 1.835 | 1.5438 / 56.03 | R1 in the patent, element 1 |
| 3 | even asphere | -6.269 | 0.2 | air | R2 in the patent |
| 4 | XY polynomial | -9.343 | 0.29 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | XY polynomial | 4.308 | 1.144 | air | R4 in the patent |
| 6 | even asphere | 19.292 | 0.425 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -5.833 | 0.05 | air | R6 in the patent |
| 8 | even asphere | 53.609 | 0.25 | 1.5438 / 56.03 | R7 in the patent, element 4 |
| 9 | even asphere | 2.217 | 1.904 | air | R8 in the patent |
| 10 | even asphere | -9.875 | 0.662 | 1.5346 / 55.69 | R9 in the patent, element 5 |
| 11 | even asphere | -18.29 | 0.5 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.34 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.08056 | -2.0074E-04 | 1.6837E-04 | -6.5370E-04 | 6.3233E-04 | -3.1588E-04 | 7.2859E-05 | -6.5381E-06 |
| 3 | 8.0341 | 5.2333E-03 | 7.4218E-03 | -3.8256E-03 | 2.4469E-03 | -1.2413E-03 | 3.2626E-04 | -3.2282E-05 |
| 6 | -37 | -2.9784E-02 | -3.6594E-02 | -6.2538E-03 | 4.3225E-02 | -4.5133E-02 | 1.8801E-02 | -2.6319E-03 |
| 7 | 1.1341 | -5.3540E-02 | 3.5516E-02 | -2.2383E-02 | -1.3600E-02 | 1.7550E-02 | -6.4772E-03 | 9.0632E-04 |
| 8 | -10 | -7.9573E-02 | 1.8942E-01 | -1.3570E-01 | -1.7780E-02 | 8.0746E-02 | -4.9230E-02 | 1.3432E-02 |
| 9 | -3.8471 | 1.3622E-02 | 1.0975E-01 | -1.1836E-01 | 5.4043E-02 | -5.4153E-03 | -3.5905E-03 | 8.3858E-04 |
| 10 | 4.321 | -3.3872E-02 | 2.6204E-02 | -2.0645E-02 | 1.1884E-02 | -4.3910E-03 | 9.6697E-04 | -1.1299E-04 |
| 11 | -10 | -5.4578E-02 | 2.4540E-02 | -1.1492E-02 | 5.2310E-04 | 2.5414E-03 | -1.4982E-03 | 4.0864E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.5112E-03 | 0 |
| 9 | 0 | 0 |
| 10 | 5.4261E-06 | 0 |
| 11 | -5.6832E-05 | 3.2715E-06 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | 9.5476 | 4.9317 |
| x^4 y^0 | -4.0547E-02 | -4.7167E-02 |
| x^2 y^2 | -8.1280E-02 | -9.4524E-02 |
| x^0 y^4 | -4.0716E-02 | -4.7325E-02 |
| x^6 y^0 | 3.8485E-02 | 3.6305E-02 |
| x^4 y^2 | 1.1561E-01 | 1.0976E-01 |
| x^2 y^4 | 1.1615E-01 | 1.1008E-01 |
| x^0 y^6 | 3.8660E-02 | 3.6487E-02 |
| x^8 y^0 | 4.4178E-03 | 1.5635E-03 |
| x^6 y^2 | 1.8332E-02 | 5.8509E-03 |
| x^4 y^4 | 2.6634E-02 | 7.6299E-03 |
| x^2 y^6 | 1.7582E-02 | 5.2904E-03 |
| x^0 y^8 | 4.4790E-03 | 1.7387E-03 |
| x^10 y^0 | -2.7073E-02 | -2.1717E-02 |
| x^8 y^2 | -1.3621E-01 | -1.0933E-01 |
| x^6 y^4 | -2.7198E-01 | -2.1686E-01 |
| x^4 y^6 | -2.7177E-01 | -2.1828E-01 |
| x^2 y^8 | -1.3602E-01 | -1.0873E-01 |
| x^0 y^10 | -2.7208E-02 | -2.2133E-02 |
| x^12 y^0 | 2.2108E-02 | 1.9072E-02 |
| x^10 y^2 | 1.3278E-01 | 1.1480E-01 |
| x^8 y^4 | 3.3201E-01 | 2.8757E-01 |
| x^6 y^6 | 4.4266E-01 | 3.8585E-01 |
| x^4 y^8 | 3.3195E-01 | 2.8622E-01 |
| x^2 y^10 | 1.3293E-01 | 1.1486E-01 |
| x^0 y^12 | 2.2126E-02 | 1.9185E-02 |
| x^14 y^0 | -9.1150E-03 | -7.6780E-03 |
| x^12 y^2 | -6.3595E-02 | -5.3324E-02 |
| x^10 y^4 | -1.9085E-01 | -1.6285E-01 |
| x^8 y^6 | -3.1799E-01 | -2.6973E-01 |
| x^6 y^8 | -3.1816E-01 | -2.7343E-01 |
| x^4 y^10 | -1.9090E-01 | -1.5794E-01 |
| x^2 y^12 | -6.3614E-02 | -5.3883E-02 |
| x^0 y^14 | -9.0843E-03 | -7.5519E-03 |
| x^16 y^0 | 1.9697E-03 | 1.2822E-03 |
| x^14 y^2 | 1.5664E-02 | 1.0042E-02 |
| x^12 y^4 | 5.4740E-02 | 3.6328E-02 |
| x^10 y^6 | 1.0957E-01 | 7.1682E-02 |
| x^8 y^8 | 1.3683E-01 | 9.0834E-02 |
| x^6 y^10 | 1.0958E-01 | 7.2233E-02 |
| x^4 y^12 | 5.4850E-02 | 3.4312E-02 |
| x^2 y^14 | 1.5609E-02 | 1.0255E-02 |
| x^0 y^16 | 1.9584E-03 | 1.2263E-03 |
| x^18 y^0 | -1.7642E-04 | 0 |
| x^16 y^2 | -1.5779E-03 | 0 |
| x^14 y^4 | -6.2766E-03 | 0 |
| x^12 y^6 | -1.4682E-02 | 0 |
| x^10 y^8 | -2.1998E-02 | 0 |
| x^8 y^10 | -2.1968E-02 | 0 |
| x^6 y^12 | -1.4694E-02 | 0 |
| x^4 y^14 | -6.3094E-03 | 0 |
| x^2 y^16 | -1.5619E-03 | 0 |
| x^0 y^18 | -1.7556E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.85 | mm | 0.0354 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 3.457 | mm | 0.0277 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -4.385 | mm | 0.0351 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.763 | mm | 0.0541 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -4.247 | mm | 0.034 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -41.145 | mm | 0.329 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 8.425) deg | 1.32 | mm | 0.0264 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (11.105, 0) deg | 1.76 | mm | 0.0352 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (11.0475, 8.3307) deg | 2.2 | mm | 0.044 | printed | tables and text next to them |

## Printed but not compared

- Total length 7.81 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 7.81.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.907 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -4.423), `f_element3` (calculated 6.822): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source. What it found is corrected here: the missing
  focal length of element 1.
