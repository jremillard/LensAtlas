# Eye examination lens of 90 diopters by Nikon, measured by the inventor

- lens: US5430506A/figure-5-prior-art
- source: US5430506A
- example: Text for FIG. 5 and 6, older lens of Nikon, in text.md
- type: indirect ophthalmoscopy lens
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

An eye doctor holds this lens in front of the patient's eye. It makes a picture of the retina in the
air, and the doctor looks at that picture with a slit-lamp microscope. It also has to image the
pupil of the eye onto the pupil of the microscope. An older lens of Nikon with 90 diopters, measured
by the inventor for comparison. From the patent "Indirect ophthalmoscopy lens for use with slit lamp
biomicroscope" by Donald A. Volk.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives one index for each material, without its dispersion.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 5.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.5 | air | stop, pupil of the eye |
| 2 | 13.61 | 11.08 | 1.621 | side of the eye, asphere |
| 3 | -9.63 | 7.64 | air | side of the microscope, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -2.4964 |
| 3 | -2.5921 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 11.1 | mm | 0.0444 | printed | text for FIG. 5, printed as a power of 90.1 diopters |
| bf | last surface to the image | object at infinity | 7.64 | mm | 0.0306 | printed | text for FIG. 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are measured, not design values, and the text calls them approximate. The index was
  calculated by the inventor from the power.
- Object: the light from one point of a healthy, relaxed eye leaves the eye as a parallel beam, so
  the object is at infinity.
- The patent gives the eccentricity e of each surface. The conic constant is minus its square.
- Stop: the pupil of the eye. The table gives its distance from the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
