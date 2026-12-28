# Miniature camera lens with freeform surfaces, 5 elements, 5.897 mm, f/2.4

- lens: US11693210B2/embodiment-1
- source: US11693210B2
- example: Embodiment 1, tables 1, 2, 3
- type: miniature camera lens
- elements: 5
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.897
- f_number: 2.4
- half_field_deg: 22.58
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens".
It has 5 elements with 2 freeform surfaces (XY polynomials up to order 20) and 8 even aspheres. The
focal length is 5.897 mm at f/2.4, with a half field of 22.58 degrees toward the corner of the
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
- Entrance pupil diameter 2.457.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.165), (18.49, 0), (18.4013, 14.0098).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.449 | air | S1 in the patent, stop |
| 2 | XY polynomial | 1.812 | 0.94 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 3 | XY polynomial | -11.978 | 0.347 | air | R2 in the patent |
| 4 | even asphere | -5.961 | 0.228 | 1.661 / 20.53 | R3 in the patent, element 2 |
| 5 | even asphere | 3.134 | 0.512 | air | R4 in the patent |
| 6 | even asphere | 6.78 | 0.495 | 1.661 / 20.53 | R5 in the patent, element 3 |
| 7 | even asphere | -14.251 | 0.796 | air | R6 in the patent |
| 8 | even asphere | 6.241 | 0.39 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | 3.929 | 0.811 | air | R8 in the patent |
| 10 | even asphere | -3.501 | 0.676 | 1.5444 / 55.82 | R9 in the patent, element 5 |
| 11 | even asphere | -14.828 | 0.238 | air | R10 in the patent |
| 12 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R11 in the patent |
| 13 | sphere | infinity | 0.204 | air | R12 in the patent, to the image |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 22.971 | 7.4889E-02 | 8.3466E-03 | -2.6210E-02 | -2.7472E-03 | 9.3154E-03 | 1.7620E-03 | 2.6234E-04 |
| 5 | 3.7727 | 8.9448E-03 | 7.5289E-02 | -6.3892E-02 | -5.4441E-03 | 2.2173E-02 | 6.6719E-03 | -5.1501E-03 |
| 6 | -116.99 | -3.6302E-02 | 2.7441E-02 | 7.3616E-03 | 3.6480E-03 | -5.4272E-03 | -2.1835E-03 | 2.0194E-03 |
| 7 | 73.995 | -8.1661E-02 | 5.4372E-02 | -1.3759E-02 | 3.8904E-03 | 2.5698E-03 | -2.5292E-03 | 8.4057E-04 |
| 8 | 15.179 | -1.7792E-01 | 2.1711E-02 | 6.8832E-03 | -5.7811E-03 | 3.7755E-03 | -1.8957E-03 | 2.7771E-04 |
| 9 | 2.5327 | -1.2245E-01 | 2.5855E-02 | 1.9612E-03 | -6.8219E-04 | -6.1874E-04 | 2.3816E-04 | -5.5516E-05 |
| 10 | 0.61528 | -8.1787E-03 | 8.1785E-03 | -1.4423E-03 | -1.5727E-04 | 7.2592E-05 | 2.1624E-05 | -3.9751E-06 |
| 11 | -584.65 | -5.3523E-02 | 1.3516E-02 | -2.4647E-03 | 1.0053E-04 | 7.0377E-06 | -2.2169E-06 | 7.1075E-07 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -9.0213E-04 | -1.9622E-04 |
| 5 | -1.3555E-03 | -5.2343E-04 |
| 6 | 9.6355E-04 | -7.4056E-04 |
| 7 | -2.9835E-04 | -1.3312E-05 |
| 8 | -6.3429E-05 | -2.3792E-05 |
| 9 | 2.1086E-05 | -4.0987E-06 |
| 10 | 4.5442E-07 | -1.6764E-07 |
| 11 | -4.9322E-09 | -9.9593E-10 |

| term | surface 2 | surface 3 |
|---|---|---|
| K | 0.011757 | 86.3 |
| x^4 y^0 | -1.5426E-03 | 3.6251E-02 |
| x^2 y^2 | -3.0593E-03 | 7.2511E-02 |
| x^0 y^4 | -1.3905E-03 | 3.6615E-02 |
| x^6 y^0 | 3.0982E-03 | -6.9656E-03 |
| x^4 y^2 | 9.3929E-03 | -2.0852E-02 |
| x^2 y^4 | 9.2821E-03 | -2.1040E-02 |
| x^0 y^6 | 3.1890E-03 | -6.9981E-03 |
| x^8 y^0 | -4.7618E-03 | 9.5221E-03 |
| x^6 y^2 | -1.8876E-02 | 3.8088E-02 |
| x^4 y^4 | -2.8828E-02 | 5.7464E-02 |
| x^2 y^6 | -1.8760E-02 | 3.7897E-02 |
| x^0 y^8 | -4.7480E-03 | 9.5459E-03 |
| x^10 y^0 | 4.6786E-03 | -3.2339E-03 |
| x^8 y^2 | 2.3496E-02 | -1.6077E-02 |
| x^6 y^4 | 4.6757E-02 | -3.2747E-02 |
| x^4 y^6 | 4.6673E-02 | -3.1884E-02 |
| x^2 y^8 | 2.3560E-02 | -1.6101E-02 |
| x^0 y^10 | 4.6729E-03 | -3.1941E-03 |
| x^12 y^0 | -1.2772E-03 | -1.9369E-03 |
| x^10 y^2 | -7.6964E-03 | -1.1335E-02 |
| x^8 y^4 | -1.9161E-02 | -2.9146E-02 |
| x^6 y^6 | -2.5626E-02 | -3.7779E-02 |
| x^4 y^8 | -1.9317E-02 | -2.8583E-02 |
| x^2 y^10 | -7.6970E-03 | -1.1420E-02 |
| x^0 y^12 | -1.2868E-03 | -1.9247E-03 |
| x^14 y^0 | -4.9146E-04 | -9.3830E-04 |
| x^12 y^2 | -3.5560E-03 | -6.3404E-03 |
| x^10 y^4 | -1.0409E-02 | -2.0662E-02 |
| x^8 y^6 | -1.7417E-02 | -3.2963E-02 |
| x^6 y^8 | -1.7562E-02 | -3.1674E-02 |
| x^4 y^10 | -1.0584E-02 | -2.0710E-02 |
| x^2 y^12 | -3.5659E-03 | -6.1516E-03 |
| x^0 y^14 | -4.9955E-04 | -9.6428E-04 |
| x^16 y^0 | 2.4772E-04 | 1.4819E-03 |
| x^14 y^2 | 1.8849E-03 | 1.2105E-02 |
| x^12 y^4 | 6.7879E-03 | 4.0155E-02 |
| x^10 y^6 | 1.3309E-02 | 8.1867E-02 |
| x^8 y^8 | 1.7029E-02 | 1.0257E-01 |
| x^6 y^10 | 1.3540E-02 | 8.2962E-02 |
| x^4 y^12 | 6.7040E-03 | 3.8522E-02 |
| x^2 y^14 | 1.8230E-03 | 1.2212E-02 |
| x^0 y^16 | 2.4295E-04 | 1.4325E-03 |
| x^18 y^0 | 7.4138E-05 | 8.9589E-04 |
| x^16 y^2 | 6.6724E-04 | 8.0630E-03 |
| x^14 y^4 | 2.8959E-03 | 3.1221E-02 |
| x^12 y^6 | 6.3306E-03 | 7.4271E-02 |
| x^10 y^8 | 9.8432E-03 | 1.1001E-01 |
| x^8 y^10 | 9.7284E-03 | 1.1295E-01 |
| x^6 y^12 | 6.5525E-03 | 7.3826E-02 |
| x^4 y^14 | 2.6112E-03 | 3.0019E-02 |
| x^2 y^16 | 6.4595E-04 | 8.1409E-03 |
| x^0 y^18 | 7.7945E-05 | 8.6477E-04 |
| x^20 y^0 | -4.2896E-05 | -6.0744E-04 |
| x^18 y^2 | -3.6956E-04 | -6.3747E-03 |
| x^16 y^4 | -1.8082E-03 | -2.6107E-02 |
| x^14 y^6 | -5.4398E-03 | -6.9622E-02 |
| x^12 y^8 | -7.9922E-03 | -1.2875E-01 |
| x^10 y^10 | -1.1034E-02 | -1.4429E-01 |
| x^8 y^12 | -7.7592E-03 | -1.3078E-01 |
| x^6 y^14 | -5.1393E-03 | -7.0098E-02 |
| x^4 y^16 | -1.5140E-03 | -2.4270E-02 |
| x^2 y^18 | -3.4380E-04 | -6.5647E-03 |
| x^0 y^20 | -4.1792E-05 | -5.6581E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.897 | mm | 0.0236 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -3.042 | mm | 0.0243 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 6.938 | mm | 0.0555 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | -20.627 | mm | 0.165 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.562 | mm | 0.0685 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 14.165) deg | 1.5 | mm | 0.03 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (18.49, 0) deg | 2 | mm | 0.04 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (18.4013, 14.0098) deg | 2.5 | mm | 0.05 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.847 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.847.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.449 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element2` (calculated -3.077), `f_element3` (calculated 7.016): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
