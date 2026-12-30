# Contact lens of three cemented parts that makes the image of the retina by itself

- lens: US5757464A/example-3
- source: US5757464A
- example: Table III, FIG. 3, in text.md
- type: contact lens for eye examination
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Donald A. Volk that a doctor puts on the eye to see the retina through a slit lamp
microscope. Three cemented parts do the whole work without a second lens. The part on the cornea is
small enough for surgery inside the eye.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.7 | 3.5 | 1.883 | element 1, on the cornea, diameter 11 |
| 2 | -5.7 | 0.5 | 1.491 | element 2, cement or plastic, diameter 11.5 |
| 3 | 8.3 | 5.5 | 1.883 | element 3, diameter 14, asphere |
| 4 | -8.9 | 8.171553 | air | diameter 14, to the image of the retina, asphere |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 3 | -1.93724 |
| 4 | -2.28734 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| length | length from the first to the last surface |  | 9.5 | mm | 0.01 | printed | Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At 40 degrees the focus lies 8.3 to 8.8 mm behind the last face, so the image is only slightly
  curved, as the text says.
- The stop is the pupil of the eye. Its place is only drawn; 3 mm is the usual distance.
- The patent starts at the eye: light comes from the retina, leaves the eye as parallel bundles and
  forms an image of the retina in air. It prints radii without a direction: plus for convex and
  minus for concave faces. Here they have the usual signs.
- The table has distances from the top of the cornea. The thicknesses are their differences.
- The table was read by an AI from the text of the patent and traced before it was taken.
