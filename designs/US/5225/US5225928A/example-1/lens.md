# Laser diode lens for the cold and the heat, cemented doublet, 56.68 mm

- lens: US5225928A/example-1
- source: US5225928A
- example: Table 1 in text.md
- type: laser lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.68
- f_number: 2.94
- wavelength_um: 0.78
- reading: AI

## Description

A laser lens by Spectra-Physics Laserplane, Inc. from the patent "Focus compensating lens for use in
extreme temperatures". It has 2 elements with spherical surfaces only. The focal length is 56.68 mm
at f/2.94.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm and 20 degrees C. The glasses are SFN64 and SF56 of Schott; at 70
  degrees C and 793 nm the indices are 1.690624 and 1.765540, at -30 degrees C and 767 nm 1.691831
  and 1.766678.
- The patent gives the sizes of the radii and says which surface is convex or concave; the signs
  follow from that.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.06 | 5.2 | 1.691214 | element 1 |
| 2 | -26.61 | 5.7 | 1.766089 | element 2 |
| 3 | -263.59 | 50.84607 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.68 | mm | 0.227 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is chosen so that the changes of index with temperature and with the wavelength of the
  laser diode cancel.
- The F-number is the focal length divided by the printed clear aperture, 19.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
