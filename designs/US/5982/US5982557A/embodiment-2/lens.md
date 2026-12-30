# Eyepiece of a camera viewfinder with eyesight correction

- lens: US5982557A/embodiment-2
- source: US5982557A
- example: Embodiment 2, Table 2, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece behind the focusing screen and prism of a single-lens reflex camera, by Nikon. Moving
one lens adapts it to the eyesight of the user from about -2.8 to +1 diopters. The table runs from
the image on the screen to the eye. The prism is given as a straight block of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Vergence at the eye: negative if the light spreads, as from a near object. The patent calls it
  visibility.

## System

- Object at a distance of 0.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d6 | d8 | d10 |
|---|---|---|---|
| 1 | 0.8 | 5.9 | 18.36 |
| 2 | 2.98 | 3.72 | 20.5 |
| 3 | 5.4 | 1.3 | 22.86 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.49108/57.57 |  |
| 2 | infinity | 1.9 | air |  |
| 3 | infinity | 90.775 | 1.51680/64.10 |  |
| 4 | infinity | 0.5 | air |  |
| 5 | 66.083 | 1 | 1.80518/25.35 |  |
| 6 | 28.017 | d6 | air |  |
| 7 | 28.311 | 4.5 | 1.80411/46.54 |  |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1 | 1.52216/58.80 |  |
| 10 | infinity | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence_1 | vergence of the light at the eye | paraxial, position 1 | -2.81 | diopter | 0.03 | printed | visibility in Table 2, text.md |
| vergence_2 | vergence of the light at the eye | paraxial, position 2 | -1 | diopter | 0.03 | printed | visibility in Table 2, text.md |
| vergence_3 | vergence of the light at the eye | paraxial, position 3 | 0.95 | diopter | 0.03 | printed | visibility in Table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: -2.81, -1.00, 0.95 diopters in the positions 1 to 3. The focal length of the two
  lenses together is 81.82, 75.56, 69.64 mm.
- The ratios of the focal lengths printed below the table follow too.
- The table was read by an AI from the text of the patent and traced before it was taken.
