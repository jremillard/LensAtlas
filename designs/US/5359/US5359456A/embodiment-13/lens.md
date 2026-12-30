# Endoscope objective with gradient glass, f = 1, embodiment 13

- lens: US5359456A/embodiment-13
- source: US5359456A
- example: Embodiment 13
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.009
- f_number: 2.463
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope. The image lies on the flat last surface, where an image
guide or a sensor can be cemented on. A lens of gradient glass is in the front group, before the
stop, and takes away the color of the edge of the picture. The image has to come out on the last
surface, which is a sharp test of the gradient. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 16.7771 from surface 1.
- Stop: surface 3.
- F-number 2.463 (printed for the lens; the focal length divided by it is used as the entrance pupil
  diameter).
- Field: image heights up to 1.0066.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: at the last surface, calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8948 | gradient 1 |  |
| 2 | 0.9693 | 0.728 | air |  |
| 3 | infinity | 0.0739 | air | stop |
| 4 | 11.1017 | 2.3934 | gradient 2 |  |
| 5 | -1.6987 | 0.5694 | air |  |
| 6 | 2.1751 | 1.1327 | 1.58913/61.18 |  |
| 7 | -1.9573 | 1.6244 | 1.84666/23.78 |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -5.3096E-02 | 0 | 0 |
| 1 | 0.4861 | 1.7675 | -5.8406E-02 | 0 | 0 |
| 1 | 0.6563 | 1.7425 | -5.0821E-02 | 0 | 0 |
| 2 | 0.5876 | 1.58913 | -6.4647E-02 | 1.1784E-03 | -5.4876E-04 |
| 2 | 0.4861 | 1.596 | -6.5578E-02 | 1.2196E-03 | -5.4876E-04 |
| 2 | 0.6563 | 1.58618 | -6.4162E-02 | 1.1607E-03 | -5.4876E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.009 | mm | 0.00404 | printed | heading of embodiment 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed value 40.0 for the dispersion of N1 of the second gradient does not agree with the
  three printed values of N1 (they give 45.7). One digit is wrong somewhere. The d line and the
  focal length are not touched by it.
- The patent does not print the image distance. The paraxial image falls on the flat last surface
  (within 0.01 mm), so that surface is taken as the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
