# Optical disc lens, NA 0.65, 6 lenses with a long working distance

- lens: US4523817A/embodiment-5
- source: US4523817A
- example: Embodiment 5, in text.md
- type: optical disc lens or collimator
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.65
- wavelength_um: 0.82
- reading: AI

## Description

A lens that focuses laser light on an optical disc, by Olympus. A weak positive and a negative group
spread the light, so that the last group can focus it from a larger distance. All surfaces are
spheres. From the patent "Lens system for optically recorded disks". All lengths are for a focal
length of 1 and have to be scaled.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 820 nm.

## System

- Object at infinity.
- Stop: 0.1924 behind surface 6, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1881 | 0.4835 | 1.68702 | index at the d line 1.6968 / 56.49 |
| 2 | -2.0298 | 0.1203 | 1.76349 | index at the d line 1.78472 / 25.68 |
| 3 | infinity | 0.1491 | air |  |
| 4 | -1.6478 | 0.1203 | 1.76349 | index at the d line 1.78472 / 25.68 |
| 5 | 2.1054 | 0.3368 | 1.49226 | index at the d line 1.497 / 81.61 |
| 6 | infinity | 0.1924 | air |  |
| 7 | 3.841 | 0.4787 | 1.49226 | index at the d line 1.497 / 81.61 |
| 8 | -2.4535 | 0.0241 | air |  |
| 9 | 3.2305 | 0.4089 | 1.76061 | index at the d line 1.7725 / 49.66 |
| 10 | -5.3187 | 0.0241 | air |  |
| 11 | 0.842 | 0.433 | 1.76061 | index at the d line 1.7725 / 49.66 |
| 12 | 1.6841 | 0.34248 | air |  |
| 13 | infinity | 0.3608 | 1.49388 | cover of the disc |

The number in the material column is the index at 820 nm, the wavelength of the laser. The remarks
have the index and the Abbe number at the d line, as printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.002 | printed | lens table |
| focal_first | focal length of the first group, surfaces 1 to 3 |  | 3.574 | mm | 0.004 | printed | lens table |
| focal_front | focal length of the first two groups, surfaces 1 to 6 |  | -4.462 | mm | 0.01 | printed | lens table |
| focal_last | focal length of the last group, surfaces 7 to 12 |  | 0.846 | mm | 0.002 | printed | lens table |
| focus_without_disc | distance from the last lens surface to the paraxial focus, without the cover of the disc |  | 0.584 | mm | 0.002 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indexes at the d line and does not name the wavelength of its other numbers.
  With them the focal length would be 0.97 to 0.98. With the catalog indexes of these glasses at 820
  nm, a usual laser of disc players, all five printed focal lengths and distances follow from the
  table within 0.1 percent. So the index at 820 nm is entered here: 1.6968 / 56.49 is 1.68702
  (hikari J-LAK14), 1.78472 / 25.68 is 1.76349 (schott N-SF11), 1.497 / 81.61 is 1.49226 (schott
  N-PK52A), 1.7725 / 49.66 is 1.76061 (hoya TAF1). (Examples 1 to 4 fit at 780 nm.)
- Stop: the patent puts it just in front of the third group and gives no distance. The whole space
  is taken.
- The cover of the disc, 0.3608 thick with the index 1.49388, is printed. The space in front of it
  is calculated from the printed distance WD' = 0.584, which is for the lens without the cover.
- The table was read by an AI from the text of the patent and traced before it was taken.
