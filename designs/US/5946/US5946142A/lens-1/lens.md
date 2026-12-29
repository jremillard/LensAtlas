# Projection television lens with liquid cooling, 90.49 mm F/0.96, lens 1

- lens: US5946142A/lens-1
- source: US5946142A
- example: Table 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.49
- f_number: 0.96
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
| 1 | 91.403 | 8.874 | 1.49334/57.9 | asphere |
| 2 | 280.37 | 15.473 | air | asphere |
| 3 | -596.5 | 9.2 | 1.49334/57.9 | asphere |
| 4 | -590 | 8.7068 | air | asphere |
| 5 | 81.066 | 25 | 1.59137/61.25 |  |
| 6 | -235 | 1.08 | air |  |
| 7 | -270 | 4 | 1.58890/30.30 |  |
| 8 | -450 | 10.8 | air | asphere |
| 9 | 18535 | 8.4 | 1.49334/57.9 | asphere |
| 10 | -225 | 30 | air | asphere |
| 11 | -56 | 3.405 | 1.49334/57.9 | asphere |
| 12 | -58 | 11.49 | 1.44704 | cooling liquid |
| 13 | infinity | 14.1 | 1.56232 | face plate of the tube |
| 14 | -350 | 0 | air | phosphor of the tube, image surface |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.205306 | 1.27801E-06 | -1.3574E-09 | 3.77495E-13 | -3.40452E-17 |
| 2 | 1.5 | -9.32634E-08 | 1.54377E-10 | -7.28237E-14 | 2.08978E-17 |
| 3 | 8 | 2.38533E-06 | 1.25739E-10 | -1.02973E-13 | 2.20148E-17 |
| 4 | 8.3999996 | 1.91166E-06 | -5.03454E-10 | 1.55701E-13 | -1.27999E-17 |
| 8 | 0 | -1.74446E-07 | 1.55853E-10 | -1.07123E-13 | 2.70771E-17 |
| 9 | -15.3 | -2.64597E-07 | 1.96982E-09 | -1.17973E-12 | 1.13858E-16 |
| 10 | 0 | 9.74735E-07 | 1.85426E-09 | -7.84582E-13 | 4.27076E-17 |
| 11 | 0 | -1.34293E-06 | 7.37058E-10 | -1.53851E-13 | 2.42038E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.49 | mm | 0.362 | printed | table header and Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image surface is the curved phosphor, surface 14. The printed focal length counts it as a
  surface with air behind it, so the table is given that way here too.
- The aspheres balance the lens for its large opening: the outer rays meet close to the phosphor,
  the paraxial image lies 0.25 in front of it.
- Other patents of the family (US6046860A, US6243211B1, US6396641B2, US6624950B2, US6801366B2) print
  the same tables. All were compared, and where one had a misprint the number of the others was
  taken.
- Wavelength: the indices are those of green light (acrylic glass 1.49334); the text says only that
  green is the main color.
- Misprint: the sign of A8 of surface 11 (AG) is missing in all patents of the family. With
  -1.53851E-13 the asphere departs from flat by -20.744 at a radius of 42.5, as Table 15 prints;
  with + it is -17.47.
- Tables 12 to 15 print how far surfaces 1, 8, 10 and 11 depart from a plane near the edge. The
  aspheres here give the same numbers to 0.001.
- The light was followed up to a numerical aperture of 0.41 at the phosphor. The outermost rays of
  the printed F-number miss the focus in some of the ten lenses; the patent does not say how large
  the lenses are.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Field: the text gives a half field of 36 degrees for all embodiments, with a picture of 5.33
  inches on the tube and 60 inches on the screen.
