# Loupe for dentists and surgeons, 2.3 times, extra long working distance

- lens: US5463500A/table-3
- source: US5463500A
- example: Table 3, in text.md
- type: loupe
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A small Galilean telescope that is worn on a pair of glasses by dentists and surgeons. A cemented
pair is the objective and a hollow lens is the eyepiece. Three working distances need only another
front face of the eyepiece.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 575 from surface 1.
- Stop: surface 6.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.24 | 6.5 | 1.517 / 64.2 | patent R_5 |
| 2 | -48.006 | 1.5 | 1.805 / 25.4 |  |
| 3 | -93.987 | 21.14 | air |  |
| 4 | -25.11 | 1 | 1.517 / 64.2 |  |
| 5 | 44.86 | 18 | air | patent R_1 |
| 6 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| eyepiece_radius | radius of the eyepiece on the side of the eye |  | 44.86 | mm | 0.179 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the eye. They are turned round here, so that the light comes
  from the patient.
- The radii are printed without signs. Of all combinations only this one (a hollow eyepiece on both
  faces and a cemented pair whose last face is bent the same way as the cement) makes a telescope
  for these distances; it is also free of color errors.
- The working distance is not printed. 575 mm is calculated: from there the light leaves parallel.
  The angular magnification of 2.25 is calculated as well.
- Eye distance: not printed. 18 mm is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
