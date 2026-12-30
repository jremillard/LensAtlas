# Eye examination lens of 79 diopters, two lenses

- lens: US5430506A/figure-15c
- source: US5430506A
- example: Table II, FIG. 15c, in text.md
- type: indirect ophthalmoscopy lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.7
- wavelength_um: 0.5876
- reading: AI

## Description

An eye doctor holds this lens in front of the patient's eye. It makes a picture of the retina in the
air, and the doctor looks at that picture with a slit-lamp microscope. It also has to image the
pupil of the eye onto the pupil of the microscope. Two lenses, only one surface is aspheric. From
the patent "Indirect ophthalmoscopy lens for use with slit lamp biomicroscope" by Donald A. Volk.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives one index for each material, without its dispersion.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.95 | air | stop, pupil of the eye |
| 2 | infinity | 8 | 1.734 | surface 82 |
| 3 | -12.32 | 0.5 | air | surface 84, asphere |
| 4 | 36.88 | 4.5 | 1.734 | surface 88 |
| 5 | infinity | 9.71 | air | surface 90 |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.933156 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 12.7 | mm | 0.0508 | printed | Table II |
| bf | last surface to the image | object at infinity | 9.71 | mm | 0.0388 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the focal length as "approximately 12.7 mm" for all five.
- Object: the light from one point of a healthy, relaxed eye leaves the eye as a parallel beam, so
  the object is at infinity.
- The patent gives the eccentricity e of each surface. The conic constant is minus its square.
- Stop: the pupil of the eye. The table gives its distance from the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
