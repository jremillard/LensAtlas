# Endoscope objective with gradient glass, f = 1, embodiment 31

- lens: US5359456A/embodiment-31
- source: US5359456A
- example: Embodiment 31
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 2.439
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. The image lies on the flat last surface, where an image
guide or a sensor can be cemented on. A lens of gradient glass behind the stop has strong power of
its own, so few lenses are needed and the field is flat. The image has to come out on the last
surface, which is a sharp test of the gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 16.2866 from surface 1.
- Stop: surface 3.
- F-number 2.439 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 0.9772.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5429 | gradient 1 |  |
| 2 | 0.9262 | 0.7386 | air |  |
| 3 | infinity | 0.1323 | air | stop |
| 4 | 8.4788 | 2.3626 | gradient 2 |  |
| 5 | -1.7368 | 0.4522 | air |  |
| 6 | 2.1579 | 1.1059 | 1.58913/61.18 |  |
| 7 | -1.9001 | 1.8039 | 1.84666/23.78 |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -5.4518E-02 | 0 | 0 |
| 1 | 0.4861 | 1.68563 | -6.2151E-02 | 0 | 0 |
| 1 | 0.6563 | 1.6633 | -5.1247E-02 | 0 | 0 |
| 2 | 0.5876 | 1.58913 | -6.0781E-02 | -5.6118E-05 | -6.1034E-05 |
| 2 | 0.4861 | 1.596 | -6.149E-02 | -5.6773E-05 | -6.1746E-05 |
| 2 | 0.6563 | 1.58618 | -6.0477E-02 | -5.5838E-05 | -6.0729E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | heading of embodiment 31 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
