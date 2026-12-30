# Endoscope objective with gradient glass, f = 1, embodiment 28

- lens: US5359456A/embodiment-28
- source: US5359456A
- example: Embodiment 28
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.516
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. A lens of gradient glass behind the stop has strong power
of its own, so few lenses are needed and the field is flat. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 15.1515 from surface 1.
- Stop: surface 3.
- F-number 2.516 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.9091.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.404 | 1.51633/64.15 |  |
| 2 | 1.0932 | 0.5706 | air |  |
| 3 | infinity | 0.3179 | air | stop |
| 4 | -6.1292 | 2.9043 | gradient 1 |  |
| 5 | -2.5847 | 1.4989 | gradient 2 |  |
| 6 | infinity | 0.0257482 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.58913 | -2.0056E-01 | 1.5606E-03 | 3.4841E-05 |
| 1 | 0.4861 | 1.596 | -2.0292E-01 | 1.5839E-03 | 3.545E-05 |
| 1 | 0.6563 | 1.58618 | -1.9955E-01 | 1.5507E-03 | 3.4579E-05 |
| 2 | 0.5876 | 1.6 | 4.1751E-02 | -8.224E-03 | -1.4197E-04 |
| 2 | 0.4861 | 1.6105 | 4.944E-02 | -8.3679E-03 | -1.6682E-04 |
| 2 | 0.6563 | 1.5955 | 3.8456E-02 | -8.1623E-03 | -1.3132E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 28 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N2 of the first gradient at the d line as 0.15606 x 10^2. The rows of the other
  two wavelengths, 0.15507 x 10^-2 and 0.15839 x 10^-2, show that 10^-2 is meant.
- In most embodiments of this patent the image lies on the flat last surface. Here it is a little
  behind the last surface, and the distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
