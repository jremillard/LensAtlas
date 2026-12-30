# Lens in the form of a ball with a thin air gap as stop, 12 mm, f/2.5, 120 degrees

- lens: US10185134B2/table-2
- source: US10185134B2
- example: Table 2 in text.md
- type: wide angle lens, ball lens
- elements: 6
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

All surfaces have the same center, so the lens images equally well in every direction. A gap of 5 um
of air around the core reflects light that meets it too obliquely (total reflection) and so acts as
a round aperture stop for every direction. By The Regents of the University of California, from the
patent "Total internal reflection aperture stop imaging".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given as one surface.
- F-number 2.5 (printed for the ball lens).
- Half field: 60 degrees.
- Image: surface 13, sphere with the radius -12.022.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.477 | 5.506 | 1.696 / 36.29 | KZFS12, element 1 |
| 2 | 4.971 | 0.24 | air |  |
| 3 | 4.731 | 2.331 | 2.0033 / 28.27 | S-LAH79, element 2 |
| 4 | 2.4 | 0.005 | air | layer that acts as the stop by total reflection |
| 5 | 2.395 | 4.79 | 1.79952 / 42.37 | N-LAF36, element 3 |
| 6 | -2.395 | 0.01 | 1.56 / 43 | glue NOA61 |
| 7 | -2.405 | 2.331 | 2.0033 / 28.27 | S-LAH79, element 4 |
| 8 | -4.736 | 0.78 | air |  |
| 9 | -5.516 | 3.703 | 1.8061 / 40.61 | N-LASF43, element 5 |
| 10 | -9.219 | 0.793 | air |  |
| 11 | -10.012 | 2 | 1.54 | GG435, element 6 |
| 12 | -12.012 | 0.01 | 1.56 / 43 | glue NOA61, to the image |
| 13 | -12.022 |  |  | image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | in air, rounded in the text | 12 | mm | 0.06 | printed | Table 2 in text.md |
| image | paraxial image from the last surface | object at infinity | 0.01 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays traced at 0, 40, 60 and 80 degrees meet on the image sphere at the same angle within 0.01
  degrees. The patent names the glasses only. Their indices and Abbe numbers at the d line are those
  of the makers' catalogs (package opticalglass); for the filter glasses BG40 and GG435, which are
  not in it, 1.53 and 1.54 are used. These two have nearly no effect. The printed focal length and
  the sharp image confirm them.
- The table was read by an AI from the text of the patent and traced before it was taken.
