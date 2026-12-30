# Eyepiece, 2 elements, 22.78 mm, f/4.556

- lens: US5005955A/ocular-example-2
- source: US5005955A
- example: Ocular example 2 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.78
- f_number: 4.556
- wavelength_um: 0.5876
- reading: AI

## Description

A eyepiece by Nikon Corporation from the patent "Keplerian zoom finder optical system". It has 2
elements with spherical surfaces only. The focal length is 22.78 mm at f/4.556.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 15 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102 | 3 | 1.49108 / 57.6 | element 1 |
| 2 | -23 | 10 | air |  |
| 3 | 20 | 24 | 1.49108 / 57.6 | element 2 |
| 4 | infinity | 0.5490195 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.78 | mm | 0.0911 | printed | Ocular example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the field of view to the eye. Here the order is turned around:
  the light comes from the eye. The patent sets the eyepiece to -1.06 dioptres with the field of
  view on its last surface here; that is the calculated image distance of 0.55 mm.
- The F-number belongs to a beam of 5 mm and is not from the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
