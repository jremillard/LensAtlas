# Telephoto lens in front of a disc player's detector, 2 elements, f/6.6

- lens: US5202867A/table-3
- source: US5202867A
- example: Third embodiment, table 3
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.6
- wavelength_um: 0.82
- reading: AI

## Description

A short telephoto lens that focuses the light coming back from an optical disc onto the detector, by
Canon. A positive and a negative lens correct the color, so that jumps of the laser wavelength do
not disturb the focus signal.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 820 nm. The Abbe number is as printed.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.244 | 0.09 | 1.49225 / 81.6 | element 1 |
| 2 | -1.0764 | 0.13 | air |  |
| 3 | -0.226 | 0.08 | 1.71032 / 28.5 | element 2 |
| 4 | -1.0788 | 0.5345218 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 1 and 2 are left out: their focal lengths come out 2.5 % too short and too long. The spaces
  are printed with two digits only, too few for this kind of lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
