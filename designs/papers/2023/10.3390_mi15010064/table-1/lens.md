# Three-element lens with a curved image, 2 mm long

- lens: 10.3390_mi15010064/table-1
- source: 10.3390/mi15010064
- example: Table 1 and Table 2
- type: miniature camera lens
- elements: 3
- surfaces: even asphere, curved image
- materials: N-FK51A, SF4, P-SF8
- configurations: 1
- object: infinity
- focal_length_mm: 1.984
- f_number: 2.7
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens only 2 mm long, designed in CODE V for a sensor that is bent like a shallow bowl.
The curved image shortens the path of the outer rays and lets them arrive more steeply, which
keeps the edge of the picture brighter. It has three glass elements with aspheric surfaces and an
open stop behind the first element. The paper prints first-order data and the angles of
the outer rays at seven field angles, so it tests real ray tracing in detail.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Asphere: Z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰.
- The chief ray enters through the center of the paraxial entrance pupil. Rim rays enter through
  its edge, at +X and -X or at +Y and -Y. The pupil lies in a plane across the axis. The paper
  defines its rays by the entrance pupil, not by the stop.

## System

- Object at infinity.
- Stop: surface 3, diameter 0.56611. It only sets the position of the entrance pupil.
- Entrance pupil diameter 0.7348. It is the focal length divided by the F-number, 2.7.
- Fields, field angle in deg, in y: 0, 5, 10, 15, 20, 25, 32.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 8, sphere with the radius -3.72562.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.60809 | 0.32193 | 1.48656 / 84.468 | N-FK51A, asphere |
| 2 | 1.71796 | 0.15826 | air | asphere |
| 3 | infinity | 0.18291 | air | stop |
| 4 | 2.05032 | 0.15 | 1.75620 / 27.580 | SF4, asphere |
| 5 | 1.48313 | 0.42407 | air | asphere |
| 6 | 2.22951 | 0.26284 | 1.68893 / 31.250 | P-SF8, asphere |
| 7 | 1.50771 | 0.5 | air | asphere |
| 8 | -3.72562 |  |  | image, curved |

Materials are index / Abbe number at the d line, from the glass codes in Table 1.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.0530E-01 | 1.5254E-01 | 1.44297 | -4.21545 | 1.3683E+01 |
| 2 | 3.18955 | 1.7895E-03 | 1.2202E-01 | -9.9545E-01 | -5.2982E-01 |
| 4 | 2.70553 | -6.4165E-01 | -5.88438 | 3.1152E+01 | -1.8758E+02 |
| 5 | 5.65199 | -4.7730E-01 | -1.51130 | -2.27032 | 2.8802E-01 |
| 6 | -1.000E+02 | -5.7731E-01 | 7.0377E-01 | -2.1970E-01 | -4.5454E-02 |
| 7 | -8.5819E+01 | -3.9086E-01 | -5.8701E-02 | 1.4844E-01 | -7.1665E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.984 | mm | 0.008 | printed | text and Table 3 (1/k) |
| ih | paraxial image height, f tan(angle), magnitude | 32 deg | 1.2397 | mm | 0.012 | printed | text, section 3 |
| edge | largest distance of a rim or chief ray from the axis at the image surface | 32 deg | 1.12747 | mm | 0.01 | printed | Table 1, half the full aperture of the image |
| k1 | power of element 1 in air |  | 0.566 | 1/mm | 0.0045 | printed | Table 3 |
| k2 | power of element 2 in air |  | -0.12483 | 1/mm | 0.001 | printed | Table 3 |
| k3 | power of element 3 in air |  | -0.12596 | 1/mm | 0.001 | printed | Table 3 |
| k12 | power of elements 1 and 2 together |  | 0.51154 | 1/mm | 0.0041 | printed | Table 3 |
| delta | second principal plane from the last vertex |  | -1.48405 | mm | 0.008 | printed | Table 3 |
| inc5 | incidence of the chief ray on the curved image, magnitude | 5 deg | 5.24354 | deg | 0.1 | printed | Table 4 |
| inc10 | incidence of the chief ray on the curved image, magnitude | 10 deg | 9.79328 | deg | 0.1 | printed | Table 4 |
| inc15 | incidence of the chief ray on the curved image, magnitude | 15 deg | 13.71356 | deg | 0.1 | printed | Table 4 |
| inc20 | incidence of the chief ray on the curved image, magnitude | 20 deg | 16.20176 | deg | 0.1 | printed | Table 4 |
| inc25 | incidence of the chief ray on the curved image, magnitude | 25 deg | 15.6627 | deg | 0.1 | printed | Table 4 |
| inc32 | incidence of the chief ray on the curved image, magnitude | 32 deg | 8.54314 | deg | 0.1 | printed | Table 4 |
| nax0 | sine of half the angle between the X rim rays | 0 deg | 0.18469 |  | 0.001 | printed | Table 4 |
| nax5 | sine of half the angle between the X rim rays | 5 deg | 0.1863 |  | 0.001 | printed | Table 4 |
| nax10 | sine of half the angle between the X rim rays | 10 deg | 0.18702 |  | 0.001 | printed | Table 4 |
| nax15 | sine of half the angle between the X rim rays | 15 deg | 0.18461 |  | 0.001 | printed | Table 4 |
| nax20 | sine of half the angle between the X rim rays | 20 deg | 0.18099 |  | 0.001 | printed | Table 4 |
| nax25 | sine of half the angle between the X rim rays | 25 deg | 0.1774 |  | 0.001 | printed | Table 4 |
| nax32 | sine of half the angle between the X rim rays | 32 deg | 0.17266 |  | 0.001 | printed | Table 4 |
| nay0 | sine of half the angle between the Y rim rays | 0 deg | 0.18467 |  | 0.001 | printed | Table 4 |
| nay5 | sine of half the angle between the Y rim rays | 5 deg | 0.18894 |  | 0.001 | printed | Table 4 |
| nay10 | sine of half the angle between the Y rim rays | 10 deg | 0.1908 |  | 0.001 | printed | Table 4 |
| nay15 | sine of half the angle between the Y rim rays | 15 deg | 0.1833 |  | 0.001 | printed | Table 4 |
| nay20 | sine of half the angle between the Y rim rays | 20 deg | 0.17599 |  | 0.001 | printed | Table 4 |
| nay25 | sine of half the angle between the Y rim rays | 25 deg | 0.16322 |  | 0.001 | printed | Table 4 |
| nay32 | sine of half the angle between the Y rim rays | 32 deg | 0.1408 |  | 0.001 | printed | Table 4 |

## Printed but not compared

- Table 5, solid angles at other wavelengths, and Tables 6 to 11, transmittance and relative
  illumination: they need the coating and the glass absorption. Possible later.
- MTF, distortion and lateral color: the text only gives limits, such as "larger than 52%". The
  distortion of -1.01% does not fit the printed image size either: see the notes.

## Notes

- Table 4 prints its angle without saying what it is. The text gives the same 8.54314 degrees as
  "the incident angle of the chief ray in the image space on the curved image plane".
- The printed image height of 1.2397 is f tan(32 degrees). The full aperture of the image surface,
  2.25493, shows that the real rays land closer to the axis, at 1.1275.
- A first version of this file, before the notes above, took the angle of Table 4 as the angle to
  the axis, 1.2397 as the height of a real ray, and aimed the rays at the edge of the stop. The
  first run showed that this could not be right, and the paper was read again. `edge` was
  added then.
- **Possible mistake in the source:** the incidence angles do not follow from Table 1. They come out
  0.2 to 0.8 degrees too large. With the stop 0.048 closer to surface 2 and rays aimed at
  its real center they would fit within 0.1 degrees, but the printed apertures of surfaces 1 and 2 fit the printed stop position. The cause is
  not known. Expect `inc5` to `inc32` and `nay32` to fail.
- The paper calls the third glass of the second element N-SF4 in Tables 8 and 9 and SF4 in Table 1.
  The glass code in Table 1 is that of SF4.
- A second AI compared the numbers with the source and found no mistake.
