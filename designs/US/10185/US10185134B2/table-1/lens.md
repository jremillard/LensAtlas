# Lens in the form of a ball, solid, 12 mm, f/2.5, 120 degrees

- lens: US10185134B2/table-1
- source: US10185134B2
- example: Table 1 in text.md
- type: wide angle lens, ball lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.0
- f_number: 2.5
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

All surfaces have the same center, so the lens images equally well in every direction. A thin layer
of glue with a low index around the core reflects light that meets it too obliquely (total
reflection) and so acts as a round aperture stop for every direction. By The Regents of the
University of California, from the patent "Total internal reflection aperture stop imaging".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given as one surface.
- F-number 2.5 (printed for the ball lens).
- Half field: 60 degrees.
- Image: surface 15, sphere with the radius -11.986.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.725 | 2 | 1.53 | BG40, element 1 |
| 2 | 7.725 | 0.01 | 1.56 / 43 | glue NOA61 |
| 3 | 7.715 | 2.054 | 1.80518 / 25.43 | SF6, element 2 |
| 4 | 5.661 | 0.01 | 1.56 / 43 | glue NOA61 |
| 5 | 5.651 | 3.826 | 1.90366 / 31.32 | N-LASF46B, element 3 |
| 6 | 1.825 | 0.005 | 1.315 | layer that acts as the stop by total reflection, glue NOA1315 |
| 7 | 1.82 | 3.64 | 1.864 / 40.58 | L-LAH83, element 4 |
| 8 | -1.82 | 0.01 | 1.56 / 43 | glue NOA61 |
| 9 | -1.83 | 3.826 | 1.883 / 40.76 | N-LASF31A, element 5 |
| 10 | -5.656 | 0.01 | 1.56 / 43 | glue NOA61 |
| 11 | -5.666 | 4.3 | 2.02204 / 29.06 | LASF35, element 6 |
| 12 | -9.966 | 0.01 | 1.56 / 43 | glue NOA61 |
| 13 | -9.976 | 2 | 1.54 | GG435, element 7 |
| 14 | -11.976 | 0.01 | 1.56 / 43 | glue NOA61, to the image |
| 15 | -11.986 |  |  | image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | in air, rounded in the text | 12 | mm | 0.06 | printed | Table 1 in text.md |
| image | paraxial image from the last surface | object at infinity | 0.01 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays traced at 0, 40, 60 and 80 degrees meet on the image sphere at the same angle within 0.01
  degrees. The patent names the glasses only. Their indices and Abbe numbers at the d line are those
  of the makers' catalogs (package opticalglass); for the filter glasses BG40 and GG435, which are
  not in it, 1.53 and 1.54 are used. These two have nearly no effect. The printed focal length and
  the sharp image confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
