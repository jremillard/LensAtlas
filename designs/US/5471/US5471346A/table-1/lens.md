# US5471346A: Cassegrain telescope with spherical mirrors, focal length 248 mm

- lens: US5471346A/table-1
- source: US5471346A
- example: Table I, in text.md
- type: mirror telescope
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 248.153
- f_number: 9.926
- half_field_deg: 0.693
- wavelength_um: 0.5876
- reading: AI

## Description

A Cassegrain telescope with two spherical mirrors. A corrector of two lenses stands in front; the
small mirror is a silvered spot on the back of the last lens. The colors come together well enough
for a sharp picture from blue to red.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.693 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4.487 | air | entrance pupil, stop |
| 2 | sphere | -51.7405 | 1 | 1.51680 / 63.46 |  |
| 3 | sphere | -148.0587 | 0.653 | air |  |
| 4 | sphere | -67.5501 | 1.851 | 1.62004 / 36.37 |  |
| 5 | sphere | -50 | 55.365 | air |  |
| 6 | sphere | -125 | -55.365 | mirror | primary mirror |
| 7 | sphere | -50 | 75 | mirror | secondary mirror, on the back of the last lens |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 248.153 | mm | 0.993 | printed | table |
| bf | distance from the secondary mirror to the image |  | 75 | mm | 0.3 | printed | table, 100 - 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the index of the first lens is printed as 1.51009. With it the focal length is 235.8 mm
  instead of the printed 248.153 mm. With 1.51680, the index of the common glass BK7 with nearly the
  same Abbe number, the focal length is 248.06 mm and the image lies at the printed place.
- The table gives the image 100.000 mm behind the exit pupil, which lies 25 mm in front of the small
  mirror. The image is therefore 75 mm behind the small mirror.
- F-number: focal length divided by the printed width of the beam, 25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
