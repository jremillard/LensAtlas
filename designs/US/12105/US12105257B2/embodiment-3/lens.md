# Wide-angle lens with freeform surfaces, 8 elements, 2.059 mm, f/2

- lens: US12105257B2/embodiment-3
- source: US12105257B2
- example: Embodiment 3, tables 7, 8, 9
- type: wide-angle lens
- elements: 8
- surfaces: freeform XY polynomial, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.059
- f_number: 2
- half_field_deg: 61.16
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd., from the patent "Camera optical lens". It has
8 elements with 2 freeform surfaces (XY polynomials up to order 20) and 14 even aspheres. The focal
length is 2.059 mm at f/2, with a half field of 61.16 degrees toward the corner of the image. The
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
- Stop: surface 3.
- Entrance pupil diameter 1.03.
- Fields, field angle in deg as (x, y): (0, 0), (0, 39.625), (49.645, 0), (55.4592, 47.4551).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -11.569 | 0.336 | 1.5444 / 55.82 | R1 in the patent, element 1 |
| 2 | even asphere | 2.202 | 0.453 | air | R2 in the patent |
| 3 | sphere | infinity | -0.096 | air | S1 in the patent, stop |
| 4 | even asphere | 2.388 | 0.172 | 1.5444 / 55.82 | R3 in the patent, element 2 |
| 5 | even asphere | 2.012 | 0.049 | air | R4 in the patent |
| 6 | even asphere | 2.078 | 0.247 | 1.5444 / 55.82 | R5 in the patent, element 3 |
| 7 | even asphere | -2.781 | 0.058 | air | R6 in the patent |
| 8 | even asphere | -3.393 | 0.337 | 1.5444 / 55.82 | R7 in the patent, element 4 |
| 9 | even asphere | -2.166 | 0.051 | air | R8 in the patent |
| 10 | even asphere | 3.36 | 0.219 | 1.6613 / 20.37 | R9 in the patent, element 5 |
| 11 | even asphere | 2.038 | 0.163 | air | R10 in the patent |
| 12 | even asphere | 7.279 | 0.563 | 1.5444 / 55.82 | R11 in the patent, element 6 |
| 13 | even asphere | -3.126 | 0.184 | air | R12 in the patent |
| 14 | even asphere | -1.512 | 0.688 | 1.5444 / 55.82 | R13 in the patent, element 7 |
| 15 | even asphere | -0.872 | 0.032 | air | R14 in the patent |
| 16 | XY polynomial | 1.711 | 0.535 | 1.6449 / 22.54 | R15 in the patent, element 8 |
| 17 | XY polynomial | 0.778 | 0.511 | air | R16 in the patent |
| 18 | sphere | infinity | 0.21 | 1.5168 / 64.17 | R17 in the patent |
| 19 | sphere | infinity | 0.413 | air | R18 in the patent, to the image |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -732.86 | 2.9608E-01 | -3.8540E-01 | 3.1752E-01 | -2.1398E-01 | 8.6678E-02 | -2.0491E-02 | 9.7649E-03 |
| 2 | -2.5027 | 6.5438E-01 | -3.5916E-01 | -2.3828E+00 | 2.0377E+01 | -7.3391E+01 | 1.3124E+02 | -1.0145E+02 |
| 4 | 4.855 | 2.2074E-01 | -9.3318E-01 | 4.7442E+00 | -1.5832E+01 | 3.4127E+01 | -3.4636E+01 | -1.4711E+00 |
| 5 | -0.76081 | -1.5987E-02 | -1.9839E-02 | 1.2869E-02 | 9.8764E-02 | 2.1251E-01 | 3.1556E-01 | 1.7458E-02 |
| 6 | -0.98824 | -1.2703E-02 | -9.6199E-03 | -6.6704E-04 | 2.1811E-02 | 2.3839E-02 | 3.9097E-02 | 1.1142E-01 |
| 7 | -36.273 | 6.5979E-02 | 3.0367E-01 | -2.9369E-01 | -3.5446E-01 | 7.0141E-01 | 2.1127E+00 | -3.3582E+00 |
| 8 | -42.8 | 1.8771E-01 | -5.9782E-02 | -3.8802E-01 | 1.4601E-01 | 4.5605E-01 | -2.9409E-01 | -1.5978E+00 |
| 9 | 0.27763 | -1.4159E-01 | 6.1147E-01 | -3.0704E+00 | 6.0795E+00 | -6.5594E+00 | 2.1563E+00 | 5.1122E-01 |
| 10 | -17.378 | -5.3530E-01 | 1.3944E+00 | -4.7804E+00 | 8.9356E+00 | -1.1767E+01 | 8.5172E+00 | -2.0014E+00 |
| 11 | -0.55403 | -5.0363E-01 | 1.0614E+00 | -2.4565E+00 | 3.3552E+00 | -2.8413E+00 | 1.3520E+00 | -2.3823E-01 |
| 12 | -35.041 | -1.8579E-01 | 4.1702E-01 | -8.0346E-01 | 1.1304E+00 | -1.0590E+00 | 5.7490E-01 | -1.2190E-01 |
| 13 | 3.4763 | 5.1619E-02 | -6.9067E-01 | 2.8485E+00 | -7.2053E+00 | 1.0479E+01 | -9.1543E+00 | 4.8538E+00 |
| 14 | 0.037797 | 3.9446E-01 | -7.0034E-01 | 1.7661E+00 | -3.2600E+00 | 3.2905E+00 | -1.7963E+00 | 4.9248E-01 |
| 15 | -2.4149 | 2.6222E-02 | 6.6094E-02 | -3.1236E-01 | 8.0828E-01 | -1.0418E+00 | 6.8408E-01 | -2.2085E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.6623E-03 | 7.0786E-04 |
| 2 | -5.7197E+00 | 3.7326E+01 |
| 4 | -1.0960E+01 | 5.8108E+01 |
| 5 | -1.1150E+00 | -4.5416E+00 |
| 6 | -2.5643E-01 | -2.9474E+00 |
| 7 | 2.6013E+00 | -1.2215E+01 |
| 8 | 3.2341E+00 | -4.9082E+00 |
| 9 | -4.6117E-01 | 3.3187E+00 |
| 10 | 5.8446E-01 | 6.1092E-01 |
| 11 | 1.4300E-02 | 3.9385E-03 |
| 12 | 1.2495E-03 | -3.7232E-03 |
| 13 | -1.4528E+00 | 1.9139E-01 |
| 14 | -4.8663E-02 | -2.2020E-04 |
| 15 | 2.7554E-02 | 2.0745E-04 |

| term | surface 16 | surface 17 |
|---|---|---|
| K | -12.317 | -4.3143 |
| x^4 y^0 | -6.7123E-02 | -1.4933E-01 |
| x^2 y^2 | -1.3454E-01 | -2.9787E-01 |
| x^0 y^4 | -6.7501E-02 | -1.4941E-01 |
| x^6 y^0 | -3.7471E-01 | 9.4947E-02 |
| x^4 y^2 | -1.1234E+00 | 2.8464E-01 |
| x^2 y^4 | -1.1225E+00 | 2.8489E-01 |
| x^0 y^6 | -3.7460E-01 | 9.4909E-02 |
| x^8 y^0 | 8.2498E-01 | -5.0604E-02 |
| x^6 y^2 | 3.2997E+00 | -2.0242E-01 |
| x^4 y^4 | 4.9521E+00 | -3.0362E-01 |
| x^2 y^6 | 3.3001E+00 | -2.0232E-01 |
| x^0 y^8 | 8.2498E-01 | -5.0616E-02 |
| x^10 y^0 | -1.2624E+00 | 2.0658E-02 |
| x^8 y^2 | -6.3122E+00 | 1.0330E-01 |
| x^6 y^4 | -1.2623E+01 | 2.0658E-01 |
| x^4 y^6 | -1.2623E+01 | 2.0662E-01 |
| x^2 y^8 | -6.3121E+00 | 1.0332E-01 |
| x^0 y^10 | -1.2624E+00 | 2.0657E-02 |
| x^12 y^0 | 1.3275E+00 | -6.4760E-03 |
| x^10 y^2 | 7.9646E+00 | -3.8853E-02 |
| x^8 y^4 | 1.9912E+01 | -9.7137E-02 |
| x^6 y^6 | 2.6549E+01 | -1.2951E-01 |
| x^4 y^8 | 1.9912E+01 | -9.7123E-02 |
| x^2 y^10 | 7.9645E+00 | -3.8851E-02 |
| x^0 y^12 | 1.3274E+00 | -6.4764E-03 |
| x^14 y^0 | -9.2920E-01 | 1.4677E-03 |
| x^12 y^2 | -6.5044E+00 | 1.0275E-02 |
| x^10 y^4 | -1.9513E+01 | 3.0823E-02 |
| x^8 y^6 | -3.2522E+01 | 5.1374E-02 |
| x^6 y^8 | -3.2522E+01 | 5.1374E-02 |
| x^4 y^10 | -1.9513E+01 | 3.0825E-02 |
| x^2 y^12 | -6.5044E+00 | 1.0274E-02 |
| x^0 y^14 | -9.2925E-01 | 1.4675E-03 |
| x^16 y^0 | 3.9896E-01 | -2.1962E-04 |
| x^14 y^2 | 3.1918E+00 | -1.7569E-03 |
| x^12 y^4 | 1.1171E+01 | -6.1493E-03 |
| x^10 y^6 | 2.2342E+01 | -1.2299E-02 |
| x^8 y^8 | 2.7927E+01 | -1.5373E-02 |
| x^6 y^10 | 2.2342E+01 | -1.2298E-02 |
| x^4 y^12 | 1.1171E+01 | -6.1492E-03 |
| x^2 y^14 | 3.1918E+00 | -1.7574E-03 |
| x^0 y^16 | 3.9892E-01 | -2.1960E-04 |
| x^18 y^0 | -9.2787E-02 | 1.9074E-05 |
| x^16 y^2 | -8.3505E-01 | 1.7168E-04 |
| x^14 y^4 | -3.3403E+00 | 6.8667E-04 |
| x^12 y^6 | -7.7940E+00 | 1.6022E-03 |
| x^10 y^8 | -1.1692E+01 | 2.4029E-03 |
| x^8 y^10 | -1.1691E+01 | 2.4031E-03 |
| x^6 y^12 | -7.7939E+00 | 1.6020E-03 |
| x^4 y^14 | -3.3402E+00 | 6.8636E-04 |
| x^2 y^16 | -8.3495E-01 | 1.7114E-04 |
| x^0 y^18 | -9.2795E-02 | 1.9090E-05 |
| x^20 y^0 | 8.8826E-03 | -7.1641E-07 |
| x^18 y^2 | 8.8856E-02 | -7.1810E-06 |
| x^16 y^4 | 3.9980E-01 | -3.2294E-05 |
| x^14 y^6 | 1.0658E+00 | -8.6076E-05 |
| x^12 y^8 | 1.8651E+00 | -1.5081E-04 |
| x^10 y^10 | 2.2384E+00 | -1.8119E-04 |
| x^8 y^12 | 1.8654E+00 | -1.5074E-04 |
| x^6 y^14 | 1.0661E+00 | -8.6282E-05 |
| x^4 y^16 | 3.9993E-01 | -3.2470E-05 |
| x^2 y^18 | 8.8888E-02 | -7.4943E-06 |
| x^0 y^20 | 8.8962E-03 | -7.1080E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.059 | mm | 0.00824 | printed | tables and text next to them |
| f_element1 | focal length of element 1 in air |  | -3.355 | mm | 0.0268 | printed | tables and text next to them |
| f_element2 | focal length of element 2 in air |  | -27.879 | mm | 0.223 | printed | tables and text next to them |
| f_element3 | focal length of element 3 in air |  | 2.215 | mm | 0.0177 | printed | tables and text next to them |
| f_element4 | focal length of element 4 in air |  | 9.983 | mm | 0.0799 | printed | tables and text next to them |
| f_element5 | focal length of element 5 in air |  | -8.298 | mm | 0.0664 | printed | tables and text next to them |
| f_element6 | focal length of element 6 in air |  | 4.078 | mm | 0.0326 | printed | tables and text next to them |
| f_element7 | focal length of element 7 in air |  | 2.729 | mm | 0.0218 | printed | tables and text next to them |
| f_element8 | focal length of element 8 in air |  | -2.828 | mm | 0.0226 | printed | tables and text next to them |
| ih_y | image height of the chief ray, magnitude | field (0, 39.625) deg | 1.8 | mm | 0.036 | printed | tables and text next to them |
| ih_x | image height of the chief ray, magnitude | field (49.645, 0) deg | 2.4 | mm | 0.048 | printed | tables and text next to them |
| ih_d | image height of the chief ray, magnitude | field (55.4592, 47.4551) deg | 3 | mm | 0.06 | printed | tables and text next to them |

## Printed but not compared

- Total length 5.125 mm from the first lens to the image. It is the sum of the thicknesses, which
  gives 5.125.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers were read from the patent's text by an AI, with a script for the long tables. An
  independent ray tracer was then used to test them: focal lengths, sharpness on the axis and image
  heights.
- The stop lies 0.096 mm behind the vertex of the surface after it, inside its curve. That is why
  its thickness is negative.
- **Doubtful values** `f_element5` (calculated -8.386), `f_element8` (calculated -2.854): the focal
  lengths of this patent do not belong to the d line, although the table gives indices without
  naming another line. With the indices at 0.555 µm, estimated from the Abbe numbers, all of these
  agree.
- A second AI compared the numbers with the source and found no mistake.
