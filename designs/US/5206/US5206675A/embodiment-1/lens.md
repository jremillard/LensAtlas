# Finder eyepiece joined with a prism, first embodiment, 22.5 mm

- lens: US5206675A/embodiment-1
- source: US5206675A
- example: First Embodiment in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a camera finder by Olympus. The last prism that turns the picture upright and the
eyepiece are one piece of plastic. The prisms are listed unfolded. The image is the picture made by
the objective of the finder.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The eyepiece is traced from the eye to the picture that it shows, against the light of the real
  camera. The patent lists the surfaces from the picture, so the order is turned round and the radii
  have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air | stop |
| 2 | 20.5313 | 13 | 1.49216 / 57.5 | element 1 |
| 3 | -21.6056 | 0.2 | air | asphere |
| 4 | 168.7674 | 26 | 1.49216 / 57.5 | element 2 |
| 5 | -32.933 | 0.2537587 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.4326E-06 | 5.1499E-06 | -1.6038E-07 | 1.8203E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| picture | distance of the paraxial picture from the last surface | object at infinity | 0 | mm | 0.3 | printed | text: the image of the objective is assumed adjacent to the first lens surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length. The table gives 22.500 mm in all five examples, and
  the picture lies 0.253 mm from the first surface of the patent, which is -0.5 dioptre at the eye.
  That proves the radii, thicknesses and indices.
- In the real finder the picture of the objective lies at the last surface of this table. The patent
  leaves out the objective.
- Misprint corrected: the term G (r^8) of the aspheric surface is printed with a minus sign and
  taken as plus (+0.16038E-6 in the direction of the patent). With the printed sign the rays from
  the edge of the field miss each other by several millimeters, with plus they meet within 0.4 mm at
  15 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
