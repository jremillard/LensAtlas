# Miniature camera lens, 4 elements, 4.54 mm, f/2.07

- lens: US8014080B1/embodiment-1
- source: US8014080B1
- example: Embodiment 1, page 16 of the PDF
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 2.07
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing
system". It has 4 elements and 8 aspheric surfaces. The focal length is 4.54 mm at f/2.07, with a
half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.182 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2871 | 0.309 | 1.632 / 23.4 | element 1, asphere |
| 2 | 2.2894 | 0.333 | air | asphere |
| 3 | 4.1908 | 1.42 | 1.544 / 55.9 | element 2, asphere |
| 4 | -2.26608 | 1.202 | air | asphere |
| 5 | -0.68837 | 0.557 | 1.632 / 23.4 | element 3, asphere |
| 6 | -1.32175 | 0.087 | air | asphere |
| 7 | 1.6639 | 1.299 | 1.544 / 55.9 | element 4, asphere |
| 8 | 3.8645 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | 0.4 | 1.517 / 64.2 |  |
| 12 | infinity | 0.786 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5.01259 | -4.75726E-02 | 6.04726E-03 | -3.10597E-03 | 1.10855E-04 | 0 |
| 2 | -1.41213 | -7.92436E-02 | 9.62429E-03 | -9.48463E-03 | 1.17155E-03 | 0 |
| 3 | -5.93643 | -3.32669E-02 | -2.17666E-02 | 3.9361E-03 | -9.52133E-03 | 0 |
| 4 | -0.075377 | -1.67292E-02 | -2.13748E-03 | -2.07349E-03 | 0 | 0 |
| 5 | -1.94431 | 1.565E-02 | 9.40933E-03 | 2.73102E-03 | -1.30245E-03 | 1.2189E-04 |
| 6 | -0.675445 | 8.27291E-02 | 6.48221E-03 | -1.55081E-03 | 2.58073E-04 | 0 |
| 7 | -6.25837 | -3.53666E-03 | 2.85482E-05 | 5.24336E-05 | -1.22582E-05 | 0 |
| 8 | -6.15613 | -1.34584E-02 | 2.31506E-03 | -2.22626E-04 | 4.54896E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.786 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 16 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US08014080-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 4.5121. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 3: 1.544 here, 1.53117 there; index of
  surface 7: 1.544 here, 1.53117 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 4.51213), `bf`
  (calculated 0.768898). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
