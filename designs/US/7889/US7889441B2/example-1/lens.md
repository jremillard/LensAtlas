# Miniature camera lens, 4 elements, 4.905 mm, f/2.69

- lens: US7889441B2/example-1
- source: US7889441B2
- example: Example 1 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.905
- f_number: 2.69
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Techwin Co., Ltd. from the patent "Lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.905 mm at f/2.69, with a half field of 36.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4137 | 1.355 | 1.6935 / 53.2 | element 1, stop, asphere |
| 2 | -2.5751 | 0.1299 | air | asphere |
| 3 | -10.7993 | 0.7144 | 1.68893 / 31.2 | element 2, asphere |
| 4 | 2.5077 | 0.578 | air | asphere |
| 5 | -26.9203 | 1.3799 | 1.5312 / 56.5 | element 3, asphere |
| 6 | -1.8043 | 0.2526 | air | asphere |
| 7 | 3.1338 | 0.6424 | 1.5312 / 56.5 | element 4, asphere |
| 8 | 1.217 | 0.373 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 1.0789 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -92.0457 | 4.69987E-02 | -8.16975E-02 | 5.70241E-02 | -2.45192E-02 | 0 |
| 2 | -1.9536 | -5.75322E-02 | 3.73684E-02 | -1.94362E-02 | 1.67264E-03 | 0 |
| 3 | 38.4485 | -8.76727E-02 | 8.08933E-02 | -3.29568E-02 | 4.67278E-03 | 0 |
| 4 | -6.5984 | -7.55307E-03 | 1.60916E-02 | -4.63016E-03 | 3.82715E-04 | 0 |
| 5 | 118.4163 | 2.52424E-02 | -1.77707E-02 | 7.13316E-03 | -9.19027E-04 | 0 |
| 6 | -6.1287 | -5.91461E-02 | 3.47283E-02 | -1.53311E-02 | 3.89272E-03 | -3.52452E-04 |
| 7 | -21.3035 | -6.41858E-02 | 6.71696E-03 | 3.90142E-04 | -5.93522E-05 | 0 |
| 8 | -4.4641 | -4.63899E-02 | 8.06727E-03 | -1.10297E-03 | 8.56988E-05 | -2.8562E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.905 | mm | 0.0196 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.0789 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07889441-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 9: 1.5168 here, 1.5768 there.
