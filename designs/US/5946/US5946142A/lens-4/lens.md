# Projection television lens with liquid cooling, 89.47 mm F/1, lens 4

- lens: US5946142A/lens-4
- source: US5946142A
- example: Table 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.47
- f_number: 1.0
- half_field_deg: 36.0
- wavelength_um: 0.545
- reading: AI

## Description

A lens that throws the picture of a small cathode ray tube on the screen of a rear projection
television, by Hitachi. One glass lens does most of the work, the others are plastic with aspheres.
The last lens touches the liquid that cools the tube, so there is no air between them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of green light, about 545 nm, see the notes. The Abbe number is that of
  the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1042.6 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.06 | 8.874 | 1.49334/57.9 | asphere |
| 2 | 166.59 | 13.907 | air | asphere |
| 3 | -737.56 | 9.2 | 1.49334/57.9 | asphere |
| 4 | -188.83 | 10.482 | air | asphere |
| 5 | 90.712 | 22.7 | 1.59137/61.25 |  |
| 6 | -235 | 1.08 | air |  |
| 7 | -270 | 4 | 1.58890/30.30 |  |
| 8 | -450 | 10.8 | air | asphere |
| 9 | 18535 | 8.4 | 1.49334/57.9 | asphere |
| 10 | -241.19 | 30 | air | asphere |
| 11 | -52.268 | 3.405 | 1.49334/57.9 | asphere |
| 12 | -58 | 11.49 | 1.44704 | cooling liquid |
| 13 | infinity | 14.1 | 1.56232 | face plate of the tube |
| 14 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.205306 | 1.81161E-06 | -1.8188E-09 | 4.93904E-13 | -4.44977E-17 |
| 2 | 1.5 | 4.78526E-07 | -5.76838E-10 | 3.61505E-13 | -5.85045E-17 |
| 3 | 8 | 1.05968E-06 | 2.18392E-10 | 3.29367E-15 | -9.38718E-18 |
| 4 | 8.3999996 | 6.04039E-07 | -1.05414E-10 | 2.82509E-14 | 1.17689E-17 |
| 8 | 0 | -5.23821E-07 | 3.8615E-11 | 3.41462E-16 | 1.15405E-18 |
| 9 | -15.3 | -2.81921E-07 | 1.7744E-09 | -1.02161E-12 | 1.07908E-16 |
| 10 | 0 | 1.16291E-06 | 1.80247E-09 | -7.02182E-13 | 1.9307E-17 |
| 11 | 0 | -8.30584E-07 | -3.19962E-10 | 7.06789E-13 | -2.63143E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.47 | mm | 0.358 | printed | table header and Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 14. The printed focal length counts it as a
  surface with air behind it, so the table is given that way here too.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.19 in front of it.
- Other patents of the family (US6046860A, US6243211B1, US6396641B2, US6624950B2, US6801366B2) print
  the same tables. All were compared, and where one had a misprint the number of the others was
  taken.
- Wavelength: the indices are those of green light (acrylic glass 1.49334); the text says only that
  green is the main color.
- Tables 12 to 15 print how far surfaces 1, 8, 10 and 11 depart from a plane near the edge. The
  aspheres here give the same numbers to 0.001.
- The light was followed up to a numerical aperture of 0.41 at the phosphor. The outermost rays of
  the printed F-number miss the focus in some of the ten lenses; the patent does not say how large
  the lenses are.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives a half field of 36 degrees for all embodiments, with a picture of 5.33
  inches on the tube and 60 inches on the screen.
