# Laser scanning lens with a cylinder mirror, 100 mm

- lens: US5757534A/embodiment-3
- source: US5757534A
- example: Embodiment 3, Table 3, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere, even asphere, toroid or cylinder, mirror, tilted
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 32
- wavelength_um: 0.685
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji, followed by a cylinder mirror that folds the light and
a weak negative cylinder lens near the drum, which also serves as the dust window. Mirror and window
only work across the scan line: they image the facet of the turning mirror onto the drum. The table
runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 685 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- After the mirror the light runs against z. So thicknesses and the radii of the lenses behind the
  mirror have the other sign than in the patent, and so do their aspheric terms.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about y. A positive tilt about y turns the z axis towards +x. Its thickness follows the new z
  axis.

## System

- Object at infinity.
- Stop: 9.346 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 32 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -26.222 | 3.846 | 1.71841 |  |
| 2 | sphere | -85.116 | 1.708 | air |  |
| 3 | sphere | infinity | 6.923 | 1.71841 |  |
| 4 | sphere | -29.488 | 4.615 | air |  |
| 5 | even asphere | -57.69342 | 5.769 | 1.52215 |  |
| 6 | even asphere | -57.69342 | 59.613 | air |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | toroid | y: infinity, x: -61.094 | 0 | mirror |  |
| 9 | coordinate break |  | -15.385 |  |  |
| 10 | toroid | y: infinity, x: 71.427 | -3.846 | 1.51347 |  |
| 11 | sphere | infinity | -34.615 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 6.217049 | -1.423452E-05 | 8.334525E-10 | -6.736516E-14 | -1.631867E-18 |
| 6 | 3.963636 | -9.864287E-06 | 1.967124E-09 | 9.021538E-14 | 2.174458E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 0 | 15 | 0 | decenter first |
| 9 | 0 | 0 | 0 | 15 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 100 | mm | 0.4 | printed | data of Embodiment 3, Table 3, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 34.615 | mm | 0.15 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The radius of surface 2 is printed 85.116 without a minus sign. With -85.116 the focal length is
  100.00 mm and the focus lies 34.62 mm behind the last surface, both as printed; with 85.116 the
  focal length would be -207 mm.
- A4 of surface 5 is printed -1.423452 x 10^-3. The power must be -5: then the focus along the scan
  line stays within 0.4 mm of the drum and the spot moves evenly to 0.1 %.
- The radius of the two aspheric surfaces is printed as the curvature -0.017333.
- Across the scan line the focus lies 4 mm in front of the drum. Perhaps one of the two cylinder
  radii has a misprint; nothing was changed.
- The printed focal length of the plastic lens, 8374.5 mm, does not follow from its two equal
  curvatures, which give 3221 mm: the curvatures are rounded.
- The mirror is tilted by 15 degrees, as printed.
- Traced through the whole system up to 32 degrees on both sides (spot at 55.9 mm): along the scan
  line the focus stays within 0.4 mm of the drum. Across it the focus lies between -4.2 and -3.8 mm
  from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.75 and 0.81. The scan line is straight to
  0.00 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
