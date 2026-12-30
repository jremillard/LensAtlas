# Contact lens with a liquid middle part for looking at the whole retina, field about 160 degrees

- lens: US5757464A/example-2
- source: US5757464A
- example: Table II, FIG. 2, in text.md
- type: contact lens for eye examination
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Donald A. Volk that a doctor puts on the eye to see the retina far to the sides through a
slit lamp microscope. The part on the cornea is a shell of acrylic, filled with a liquid of index
2.11. A thick aspheric lens behind it makes a real image of the retina in air.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a color.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.55 | 0.25 | 1.491 | element 1, PMMA, on the cornea, diameter 11.7, asphere |
| 2 | -9.5 | 4.7 | 2.11 | element 2, liquid of high index, diameter 13.6 |
| 3 | -6.57 | 0.25 | 1.491 | element 3, PMMA, diameter 13.6 |
| 4 | -7.7 | 0.25 | air | diameter 16, asphere |
| 5 | 35 | 9 | 1.734 | element 4, LAL59, diameter 30, asphere |
| 6 | -13.5 | 4.67 | air | diameter 30, to the image of the retina, asphere |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 1 | -0.18 |
| 4 | -0.15 |
| 5 | -7 |
| 6 | -2.13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | plane of the curved image of the retina | 4.67 | mm | 0.7 | printed | text on FIG. 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed: image 4.67 mm behind the last face. The paraxial focus is at 5.29 mm. The image is
  curved: at 40 degrees the focus lies at 4.1 to 4.5 mm.
- The stop is the pupil of the eye. Its place is only drawn; 3 mm is the usual distance.
- The text prints a field of 158 to 160 degrees on the retina, which includes the light bending of
  the eye itself. In air, as the lens is written here, bundles of up to 40 to 50 degrees to each
  side pass the lens.
- The patent starts at the eye: light comes from the retina, leaves the eye as parallel bundles and
  forms an image of the retina in air. It prints radii without a direction: plus for convex and
  minus for concave faces. Here they have the usual signs.
- The table has distances from the top of the cornea. The thicknesses are their differences.
- The table was read by an AI from the text of the patent and traced before it was taken.
