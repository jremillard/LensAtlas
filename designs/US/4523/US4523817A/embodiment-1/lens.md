# Optical disc lens, NA 0.45, 5 lenses with a long working distance

- lens: US4523817A/embodiment-1
- source: US4523817A
- example: Embodiment 1, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

A lens that focuses laser light on an optical disc, by Olympus. A weak positive and a negative group
spread the light, so that the last group can focus it from a larger distance. All surfaces are
spheres. From the patent "Lens system for optically recorded disks". All lengths are for a focal
length of 1 and have to be scaled.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 780 nm.

## System

- Object at infinity.
- Stop: 0.3844 behind surface 4, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1555 | 0.3066 | 1.57219 | index at the d line 1.58144 / 40.75 |
| 2 | infinity | 0.1089 | air |  |
| 3 | -1.3455 | 0.3377 | 1.76583 | index at the d line 1.78472 / 25.68 |
| 4 | infinity | 0.3844 | air |  |
| 5 | -17.5732 | 0.3733 | 1.57219 | index at the d line 1.58144 / 40.75 |
| 6 | -1.6925 | 0.1089 | air |  |
| 7 | 2.3819 | 0.3244 | 1.76583 | index at the d line 1.78472 / 25.68 |
| 8 | -13.8125 | 0.0222 | air |  |
| 9 | 0.9058 | 0.3266 | 1.76583 | index at the d line 1.78472 / 25.68 |
| 10 | 1.5441 | 0.60018 | air |  |
| 11 | infinity | 0.2666 | 1.51633 | cover of the disc |

The number in the material column is the index at 780 nm, the wavelength of the laser. The remarks
have the index and the Abbe number at the d line, as printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.002 | printed | lens table |
| focal_first | focal length of the first group, surfaces 1 to 2 |  | 3.767 | mm | 0.004 | printed | lens table |
| focal_front | focal length of the first two groups, surfaces 1 to 4 |  | -3.878 | mm | 0.01 | printed | lens table |
| focal_last | focal length of the last group, surfaces 5 to 10 |  | 0.916 | mm | 0.002 | printed | lens table |
| focus_without_disc | distance from the last lens surface to the paraxial focus, without the cover of the disc |  | 0.776 | mm | 0.002 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indexes at the d line and does not name the wavelength of its other numbers.
  With them the focal length would be 0.97 to 0.98. With the catalog indexes of these glasses at 780
  nm, a usual laser of disc players, all five printed focal lengths and distances follow from the
  table within 0.1 percent. So the index at 780 nm is entered here: 1.58144 / 40.75 is 1.57219
  (ohara PBL25), 1.78472 / 25.68 is 1.76583 (schott N-SF11).
- Stop: the patent puts it just in front of the third group and gives no distance. The whole space
  is taken.
- The cover of the disc, 0.2666 thick with the index 1.51633, is printed. The space in front of it
  is calculated from the printed distance WD' = 0.776, which is for the lens without the cover.
- The table was read by an AI from the text of the patent and traced before it was taken.
