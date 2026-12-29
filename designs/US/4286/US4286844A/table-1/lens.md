# Wide-angle eyepiece, 90 degree field

- lens: US4286844A/table-1
- source: US4286844A
- example: Table I (FIG. 1)
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope eyepiece with a very wide, flat field, invented by Albert Nagler. It has three
positive groups near the eye: a cemented meniscus doublet (LI), a cemented biconvex doublet
(LII) and a single meniscus (LIII). Far in front of them, on the telescope side, is a negative
cemented doublet (LIV) that works like a Barlow lens. An internal focus and field stop lie
between LIII and LIV.

The patent lists the surfaces from the eye towards the telescope, and this file keeps that
order. Light is therefore traced backwards: parallel light leaves the eye and forms the image
that the telescope objective would have to supply. That image is virtual. It lies inside the
eyepiece, to the left of the last surface.

![FIG. 1 is this lens. The eye is on the left.](../figures/fig-1-2.png)

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1, the eye pupil. The patent gives the eye relief as "approximately 1.4F", so 14 is
  used.
- Entrance pupil diameter: not given. Use 2. No expected value depends on it.
- Fields, field angle in deg, in y: 0, 35, 45.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 14.0 | air | stop; distance from the text, approximate |
| 2 | -75.6 | 8.4 | 1.620 / 60.3 | R1, LI |
| 3 | -12.7 | 1.5 | 1.717 / 29.5 | R2 |
| 4 | -25.2 | 0.5 | air | R3 |
| 5 | 52.9 | 16.8 | 1.620 / 60.3 | R4, LII |
| 6 | -25.2 | 1.5 | 1.717 / 29.5 | R5 |
| 7 | -52.9 | 0.5 | air | R6 |
| 8 | 29.9 | 8.4 | 1.620 / 60.3 | R7, LIII |
| 9 | 75.6 | 40.5 | air | R8; l3 + l4 = 10.9 + 29.6, field stop between them |
| 10 | -23.5 | 1.5 | 1.620 / 60.3 | R9, LIV |
| 11 | 14.0 | 3.8 | 1.717 / 29.5 | R10 |
| 12 | 37.6 | -15.596 | air | R11; to the image, not printed |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.05 | printed | title of Table I |
| petzval | Petzval radius, magnitude |  | 188.3 | mm | 0.75 | printed | 18.83F, text after Table I |
| astig35 | astigmatic difference, magnitude | 35 deg | 0.21 | mm | 0.02 | printed | 0.021F at a 70 degree field |
| astig45 | astigmatic difference, magnitude | 45 deg | 0.12 | mm | 0.02 | printed | 0.012F at a 90 degree field |

## Printed but not compared

- "Field that is flat within 0.02F": the patent does not say how it is measured.
- Ranges for the focal lengths of the groups.

## Notes

- `astig45` is a weak test. With an eye relief of 12 instead of 14, which is still "approximately
  1.4F", it falls from 4.3 to 0.8.
- `petzval` is a small difference of large terms. Rounding the radii to three digits alone moves it
  by about 1.2 either way, more than the tolerance.
- A second AI compared the numbers with the source and found no mistake.
- Aperture: the text only says that the picture is sharp up to F/4.
