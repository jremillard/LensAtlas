# Tube lens with three single lenses, design 2, flat field

- lens: US5175652A/embodiment-2
- source: US5175652A
- example: embodiment 2, in text.md
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: AI

## Description

The tube lens (second objective lens) of a microscope with infinity optics, by Nikon. It takes the
parallel light from the objective and makes the first image. It is short and has a flat field with
only three single lenses. The lengths are for a focal length of 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 10.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.66 | 1.5 | 1.6223 / 53.05 |  |
| 2 | 110.45 | 3.9 | air |  |
| 3 | -28.39 | 1 | 1.57501 / 41.42 |  |
| 4 | 45.07 | 3.02 | air |  |
| 5 | -1023.8 | 1.5 | 1.62041 / 60.41 |  |
| 6 | -23.856 | 98.21195 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last radius is printed as -238.56. With this value the lens has a focal length of -77 mm. With
  -23.856, one decimal place moved, the focal length is 100.02 mm, as printed. So -23.856 is used.
- The patent gives a range for the entrance pupil, 0~-0.3 f, counted from the first surface. It is
  the back of the objective, and the lens works for this whole range.
- The table was read by an AI from the text of the patent and traced before it was taken.
