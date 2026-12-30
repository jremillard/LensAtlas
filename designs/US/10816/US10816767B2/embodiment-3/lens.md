# Miniature camera lens, 6 elements, 4.013 mm, f/2

- lens: US10816767B2/embodiment-3
- source: US10816767B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.013
- f_number: 2
- half_field_deg: 41.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.013 mm at f/2, with a half field of
41.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.284 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.759 | 0.338 | 1.5629 / 56.3 | element 1, asphere |
| 2 | 2.12 | 0.248 | air | asphere |
| 3 | 3.687 | 0.428 | 1.9069 / 56.8 | element 2, asphere |
| 4 | 8.634 | 0.309 | air | asphere |
| 5 | 12.213 | 0.279 | 1.7198 / 21 | element 3, asphere |
| 6 | 12.097 | 0.222 | air | asphere |
| 7 | -2.976 | 0.567 | 1.53 / 64.04 | element 4, asphere |
| 8 | -1.513 | 0.051 | air | asphere |
| 9 | -1.538 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -5.252 | 0.201 | air | asphere |
| 11 | 1.249 | 0.894 | 1.4982 / 36.47 | element 6, asphere |
| 12 | 1.47899 | 0.706 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.39535 | -1.5129598E-02 | 9.742329E-03 | -1.6981417E-02 | 1.2535573E-02 | -6.678941E-03 | 3.058094E-03 | -1.835471E-03 |
| 2 | 0.85126 | -1.0298437E-02 | -6.103657E-03 | 4.203447E-03 | -5.86022E-04 | -8.748837E-03 | 7.172022E-03 | -3.42535E-03 |
| 3 | -17.922 | 2.3628884E-02 | -3.5998319E-02 | -2.095306E-03 | 3.8800388E-02 | -6.6469211E-02 | 3.210178E-02 | -3.650738E-03 |
| 4 | 8.2326 | -4.4255473E-02 | -2.0108387E-02 | -3.4952525E-02 | 6.056823E-02 | -6.442011E-02 | 2.7662913E-02 | -2.365208E-03 |
| 5 | 0 | -8.0234987E-02 | -3.9730645E-02 | -5.0735526E-02 | -5.2181E-03 | 2.665619E-02 | 3.211672E-03 | -2.469588E-03 |
| 6 | 0 | -5.1443644E-02 | 3.8521364E-02 | -1.4133215E-01 | 1.5245463E-01 | -8.7768648E-02 | 2.1607979E-02 | 6.51183E-05 |
| 7 | 3.7214 | -3.4152151E-02 | 4.9740678E-02 | 6.9923629E-02 | -5.7063498E-02 | -1.2641046E-02 | 2.1046804E-02 | -3.839136E-03 |
| 8 | -0.3012 | 6.39315E-03 | -3.927271E-02 | 6.2706963E-02 | -3.68749E-02 | 1.8031757E-02 | -2.999955E-03 | -4.29264E-05 |
| 9 | -9.7194 | 3.150816E-03 | -1.886045E-01 | 3.6084028E-01 | -4.3066134E-01 | 3.0161541E-01 | -1.1125484E-01 | 1.6581489E-02 |
| 10 | -16.482 | -1.5724541E-01 | 2.4165103E-01 | -2.573706E-01 | 1.7113603E-01 | -6.3907446E-02 | 1.24E-02 | -9.7E-04 |
| 11 | -8.0766 | -1.5724541E-01 | 2.8945076E-02 | -2.184933E-03 | -2.16439E-04 | 9.69E-06 | 6.9E-06 | -6.35E-07 |
| 12 | -3.9015 | -1.0454173E-01 | 1.6843353E-02 | -2.921567E-03 | 3.01513E-04 | -1.71E-05 | 4.66E-07 | -9.64E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.013 | mm | 0.0161 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15724541), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
